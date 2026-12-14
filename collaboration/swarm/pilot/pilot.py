"""ASTRA. Run with Python 3.11+ and a directory containing the two pinned files."""

import csv, sys, re, hashlib, random, itertools
from collections import defaultdict
from pathlib import Path
from statistics import mean

PINS = {
    "ZL3b-n.txt": "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc",
    "IT2a-n.txt": "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5",
}


def digest(a):
    return hashlib.sha256(a).hexdigest()


def parse(file):
    raw = file.read_bytes()
    if digest(raw) != PINS[file.name]:
        raise ValueError("Check input " + str(file))
    meta = {}
    pages = defaultdict(dict)
    for s in raw.decode().splitlines():
        p = re.match(r"^<(f\d+[rv]\d*)>\s*<!(.*)>", s)
        if p:
            meta[p[1]] = dict(re.findall(r"\$(\w)=(\w+)", p[2]))
        m = re.match(r"^<(f\d+[rv]\d*)\.(\d+),[@+*=&~-]P\w*>\s*(.*)", s)
        if not m:
            continue
        txt = re.sub(
            "<[^>]*>", "", s[m.start(3) :].replace("<->", ".").replace("<~>", ".")
        )
        txt = re.sub(r"\[([^:\]]*)(?::[^\]]*)?\]", r"\1", txt)
        txt = re.sub(r"@\d+;", "*", txt.lower()).translate(str.maketrans("", "", "{}'"))
        w = [a for a in re.split(r"[.,\s]+", txt) if a and not set("?*") & set(a)]
        if w:
            pages[m[1]].setdefault(int(m[2]), []).extend(w)
    return meta, pages


def practice(meta):
    by = defaultdict(list)
    for p, r in meta.items():
        by[r["I"]].append(p)
    return sorted(
        p
        for group in by.values()
        for p in sorted(group, key=lambda q: digest(("practice:" + q).encode()))[
            : max(1, (15 * len(group) + 50) // 100)
        ]
    )


def one(a, b):
    if len(a) == len(b):
        return sum(i != j for i, j in zip(a, b)) == 1
    if len(a) < len(b):
        a, b = b, a
    return len(a) == len(b) + 1 and any(a[:i] + a[i + 1 :] == b for i in range(len(a)))


def page(d, rng, N):
    keys = sorted(d)
    ids = {k: i for i, k in enumerate(keys)}
    triples = [
        (ids[k], ids[k - 1], ids[k - 4])
        for k in keys
        if all(k - i in ids for i in range(1, 5))
    ]
    if not triples:
        return None
    lines = [d[k] for k in keys]
    # Each bit represents a token occurrence, including repeated tokens.
    vocab = list(map(set, lines))
    cache = {}
    for w in set.union(*vocab):
        cache[w] = [
            (int(w in g), int(len(w) >= 4 and any(one(w, x) for x in g))) for g in vocab
        ]
    data = []
    for line in lines:
        short = sum(1 << i for i, w in enumerate(line) if len(w) >= 2)
        long = sum(1 << i for i, w in enumerate(line) if len(w) >= 4)
        overlaps = [
            tuple(
                sum(1 << i for i, w in enumerate(line) if cache[w][j][k])
                for k in (0, 1)
            )
            for j in range(len(lines))
        ]
        data.append((short, long, overlaps))
    result = []
    order = list(range(len(lines)))
    for rep in range(N + 1):
        if rep:
            rng.shuffle(order)
        a = [0] * 9
        for i, j, k in triples:
            short, long, tab = data[order[i]]
            e, x = tab[order[j]]
            f, y = tab[order[k]]
            keep = long & ~(e | f)
            if not rep:
                a[0] += short.bit_count()
                a[1] += (short & e).bit_count()
                a[2] += (short & f).bit_count()
                a[3] += long.bit_count()
                a[4] += x.bit_count()
                a[5] += y.bit_count()
            a[6] += keep.bit_count()
            a[7] += (keep & x).bit_count()
            a[8] += (keep & y).bit_count()
        result.append(a if not rep else a[6:])
    return result


def delta(r):
    return (r[1] - r[2]) / r[0] if r[0] else None


def total(group):
    return list(map(sum, zip(*group)))


def main(src, dest):
    dest.mkdir(exist_ok=True, parents=True)
    meta, _ = parse(src / "ZL3b-n.txt")
    ids = practice(meta)
    assert len(meta) == 226 and len(ids) == 34
    N = 1999
    with open(dest / "pages.tsv", "w", newline="") as fp, open(
        dest / "summary.tsv", "w", newline=""
    ) as fs:
        w = csv.writer(fp, delimiter="\t", lineterminator="\n")
        s = csv.writer(fs, delimiter="\t", lineterminator="\n")
        w.writerow(
            "reading page section language exactN exact1 exact4 editN edit1 edit4 cleanN clean1 clean4".split()
        )
        s.writerow(
            "reading scope metric pages n lag1 lag4 delta_pp shuffled_pp p_ge min_drop_pp max_drop_pp".split()
        )
        for file in PINS:
            tag = file[:2]
            _, d = parse(src / file)
            allr = {}
            for p in ids:
                r = page(d[p], random.Random("ASTRA104:" + p), N)
                if r:
                    allr[p] = r
                w.writerow(
                    [
                        tag,
                        p,
                        meta[p]["I"],
                        meta[p].get("L", "?"),
                        *(r[0] if r else [0] * 9),
                    ]
                )
            for scope in ["all", "A", "B"]:
                v = [
                    r
                    for p, r in allr.items()
                    if scope == "all" or meta[p].get("L") == scope
                ]
                if not v:
                    continue
                for m, method in enumerate(["exact2", "edit4", "clean4"]):
                    g = [r[0][3 * m : 3 * m + 3] for r in v if r[0][3 * m]]
                    if not g:
                        continue
                    a = total(g)
                    obs = delta(a)
                    drop = [
                        100 * delta([x - y for x, y in zip(a, h)])
                        for h in g
                        if h[0] < a[0]
                    ]
                    ctl = ["", ""]
                    if m == 2:
                        null = [delta(total(r[k] for r in v)) for k in range(1, N + 1)]
                        assert None not in null
                        ctl = [
                            round(mean(null) * 100, 5),
                            (1 + sum(x >= obs for x in null)) / (N + 1),
                        ]
                    s.writerow(
                        [
                            tag,
                            scope,
                            method,
                            len(g),
                            *a,
                            round(obs * 100, 5),
                            *ctl,
                            *(
                                [round(min(drop), 5), round(max(drop), 5)]
                                if drop
                                else ["", ""]
                            ),
                        ]
                    )


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
