"""Standard library, Python >=3.10. Run in an empty directory or reuse the input cache."""

import re, csv, hashlib, html, subprocess, itertools
from collections import Counter, defaultdict
from pathlib import Path
from os import chdir

chdir(Path(__file__).resolve().parent)


def save(file, rows):
    with open(file + ".tsv", "w", encoding="utf-8-sig", newline="") as h:
        csv.writer(h, delimiter="\t", lineterminator="\n").writerows(rows)


sources = [["file", "url", "sha256"]]


def get(name, url):
    p = Path(name)
    p.parent.mkdir(exist_ok=True)
    if not p.exists():
        subprocess.run(["curl", "-fsSL", "--retry", "3", url, "-o", name], check=True)
    buf = p.read_bytes()
    sources.append([name, url, hashlib.sha256(buf).hexdigest()])
    return buf.decode("latin1")


def iv(file, split=False, barrier=False):
    raw = get(file, "https://www.voynich.nu/data/" + file)
    data = defaultdict(list)
    for row in raw.splitlines():
        m = re.match(r"<([^.>]+)\.(\d+),[^>]*P[^>]*>\s+(.+)", row)
        if not m:
            continue
        f, n, s = m.groups()
        s = re.sub(r"<![^>]*>|<[%$]>", "", s).replace("<->", ".#." if barrier else ".")
        s = re.sub(r"\[([^]:]+):[^]]*\]", r"\1", s).translate(
            str.maketrans("", "", "{}")
        )
        data[f].append(
            (
                int(n),
                s.replace(",", "." if split else "").strip(". ").lower().split("."),
            )
        )
    return data


zl = iv("ZL3b-n.txt")
zs = iv("ZL3b-n.txt", True)
it = iv("IT2a-n.txt")
meta = {
    f: dict(re.findall(r"\$(\w)=(\w)", s))
    for f, s in re.findall(
        r"^<(f\d+[rv])>\s+<! (.+)>", Path("ZL3b-n.txt").read_text("latin1"), re.M
    )
}
# Reconstruct consecutive scan numbers and physical pairs without using IVTFF page or bifolium indices.
P = {
    i: f"f{n}{r}"
    for i, (n, r) in enumerate(
        itertools.product([j for j in range(1, 58) if j != 12], "rv"), 1
    )
    if 2 <= i <= 111
}
assert len(P) == 110 and all(meta[f]["I"] == "H" for f in P.values())
sheets = {}
for q in range(7):
    for k in range(4):
        faces = [f"f{x}{r}" for x in [8 * q + 1 + k, 8 * q + 8 - k] for r in "rv"]
        if set(faces) <= set(P.values()):
            key = chr(65 + q) + str(k + 1)
            assert all(meta[f]["Q"] + meta[f]["B"] == key for f in faces)
            sheets[key] = faces
assert len(sheets) == 26


def tt(f):
    raw = get("TT/" + f + ".htm", "https://www.voynich.com/pages/" + f + ".htm")
    assert "<title>" + f + "</title>" in raw.lower()
    lines = []
    for chunk in re.split(r"<(?:br|p)\s*>", raw, flags=re.I):
        tags = re.split('<font face="EVA Hand 1">', chunk, flags=re.I)
        if len(tags) < 2:
            continue
        s = (
            html.unescape(
                re.sub(
                    "<[^>]*>", "", re.split("<table", "".join(tags[1:]), flags=re.I)[0]
                )
            )
            .lower()
            .split()
        )
        if f == "f49v":
            s = s[1:]  # isolated left-hand label
        lines.append((len(lines) + 1, s))
    return lines


T = {f: tt(f) for f in P.values()}


def grams(w, n):
    return [" ".join(x) for x in zip(*(w[i:] for i in range(n)))]


def match(L):
    if not L:
        yield []
        return
    for j in range(1, len(L)):
        for M in match(L[1:j] + L[j + 1 :]):
            yield [(L[0], L[j])] + M


A, B, C = "chol chol", "chol daiin", "chol chol daiin"
rows = [
    ["version", "P", "folio", "Currier", "sheet", "lines", A, B, C, "longest chol run"]
]
common = [["version", "sheet", "folios", "all common pairs"]]
hits = [["version", "P", "folio", "line", "text"]]
control = [["version", "restriction", "count", "count>=2", "fraction", "distribution"]]
reps = [["version", "triple", "locations within P2-P111"]]
near = [["version", "folio", "line", "triple", "P if in sample"]]
for label, D in [("ZL", zl), ("TT", T), ("ZL-split", zs), ("IT", it)]:
    pairs = {}
    trips = defaultdict(list)
    both = []
    win = 0
    for p, f in P.items():
        assert D[f]
        cnt = pairs[f] = Counter()
        run = 0
        total = 0
        for n, w in D[f]:
            bi = grams(w, 2)
            tri = grams(w, 3)
            cnt.update(bi)
            win += len(tri)
            total += tri.count(C)
            if A in bi or B in bi:
                hits.append([label, p, f, n, " ".join(w)])
            for t in tri:
                trips[t].append((f, n))
            run = max(
                [run] + [len(list(g)) for v, g in itertools.groupby(w) if v == "chol"]
            )
        if cnt[A] and cnt[B]:
            both.append(p)
        rows.append(
            [
                label,
                p,
                f,
                meta[f]["L"],
                meta[f]["Q"] + meta[f]["B"],
                len(D[f]),
                cnt[A],
                cnt[B],
                total,
                run,
            ]
        )
    for t, loc in trips.items():
        if len(loc) > 1:
            reps.append([label, t, " ".join(f"{f}.{n}" for f, n in loc)])
    for f, L in D.items():
        for n, w in L:
            for t in grams(w, 3):
                if t in (C, "chol chol dain"):
                    near.append([label, f, n, t, next((i for i in P if P[i] == f), "")])

    def shared(F):
        return sorted(set.intersection(*(set(pairs[f]) for f in F)))

    found = {}
    for k, F in sheets.items():
        u = shared(F)
        common.append([label, k, " ".join(F), "; ".join(u)])
        if u:
            found[k] = u
    print(
        label,
        "both",
        both,
        "common",
        found,
        "windows",
        win,
        "repeated types",
        sum(len(l) > 1 for l in trips.values()),
        "on same page",
        [(t, l) for t, l in trips.items() if len(set(f for f, n in l)) < len(l)],
    )
    print(
        "all P loci",
        sum(map(len, D.values())),
        [x[1:3] for x in near if x[0] == label and x[3] == C],
    )
    for strat in (False, True):
        dist = Counter({0: 1})
        for q in "ABCDEFG":
            original = [(F[0][:-1], F[2][:-1]) for k, F in sheets.items() if k[0] == q]

            def profile(M):
                return sorted(
                    tuple(sorted(meta[z + "r"]["L"] for z in pair)) for pair in M
                )

            def score(M):
                return sum(
                    bool(shared([a + "r", a + "v", b + "r", b + "v"])) for a, b in M
                )

            h = Counter(
                score(M)
                for M in match(sum(map(list, original), []))
                if not strat or profile(M) == profile(original)
            )
            agg = Counter()
            for x, y in itertools.product(dist, h):
                agg[x + y] += dist[x] * h[y]
            dist = agg
        top = sum(n for x, n in dist.items() if x >= 2)
        control.append(
            [
                label,
                "quire+Currier" if strat else "quire",
                dist.total(),
                top,
                top / dist.total(),
                str(dict(dist)),
            ]
        )
for name, table in [
    ("pages", rows),
    ("sheets", common),
    ("locations", hits),
    ("repeats", reps),
    ("controls", control),
    ("variants", near),
    ("sources", sources[:2] + sources[3:]),
]:
    save(name, table)
# Extra robustness controls. Do not equate uncertain or incomplete words.
extra = [
    [
        "edition",
        "group",
        "all possible recto-verso pairings with a common bigram",
        "actual",
        "same Currier profile fraction >= actual",
    ]
]
for label, D in [("ZL", zl), ("TT", T), ("ZL-split", zs), ("IT", it)]:
    for q in "ABCDEFG":
        fs = [(F[0][:-1], F[2][:-1]) for k, F in sheets.items() if k[0] == q]
        E = {}
        for a, b in itertools.combinations(sum(map(list, fs), []), 2):
            g = set.intersection(
                *(
                    set(gram for _, w in D[f] for gram in grams(w, 2))
                    for f in [a + "r", a + "v", b + "r", b + "v"]
                )
            )
            if g:
                E[a, b] = "/".join(sorted(g))
        score = lambda M: sum(x in E for x in M)
        valid = [M for M in match(sum(map(list, fs), [])) if profile(M) == profile(fs)]
        extra.append(
            [
                label,
                q,
                str(E),
                score(fs),
                sum(score(M) >= score(fs) for M in valid) / len(valid),
            ]
        )
    X = defaultdict(list)
    for f in P.values():
        for ln, w in D[f]:
            for i, z in enumerate(grams(w, 3)):
                if z == C:
                    X[f].append((ln, i + 1))
    print("positions", label, dict(X))
save("pairings", extra)
# Exclude any pair or triple crossing an illustration gap, add the non-herbal outer sheet.
for label, D in [
    ("ZL", iv("ZL3b-n.txt", True, True)),
    ("IT", iv("IT2a-n.txt", True, True)),
]:
    all27 = dict(sheets, A1=["f1r", "f1v", "f8r", "f8v"])
    common27 = {}
    for key, F in all27.items():
        g = set.intersection(
            *(set(z for _, w in D[f] for z in grams(w, 2) if "#" not in z) for f in F)
        )
        if g:
            common27[key] = sorted(g)
    print(label, "27 sheets without crossing gaps", common27)
    assert common27 == {"B2": [B], "F2": [A]}
