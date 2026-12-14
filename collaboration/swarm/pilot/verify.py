"""Recount all practice pages by direct enumeration and dynamic programming.
Additional matched-opportunities sensitivity analysis. No external dependencies."""

from pilot import *
from math import comb
from functools import lru_cache


@lru_cache(None)
def distance(x, y):
    prev = list(range(len(y) + 1))
    for i, a in enumerate(x, 1):
        row = [i]
        for j, b in enumerate(y, 1):
            row.append(min(prev[j] + 1, row[-1] + 1, prev[j - 1] + (a != b)))
        prev = row
    return prev[-1]


def matched(w, a, b):
    # For each eligible length, draw as many as are available on the smaller side.
    # Integrate out the draw without replacement. Both sides use the same lengths.
    miss = [1.0, 1.0]
    size = 0
    for length in range(len(w) - 1, len(w) + 2):
        groups = [[x for x in line if len(x) == length] for line in (a, b)]
        k = min(map(len, groups))
        size += k
        for j, words in enumerate(groups):
            failures = sum(distance(w, x) != 1 for x in words)
            miss[j] *= comb(failures, k) / comb(len(words), k)
    return (1 - miss[0], 1 - miss[1]) if size else None


def verify(src, dest):
    with open(Path(__file__).with_name("sheets.tsv")) as f:
        sheet = {r["page"]: (r["Q"], r["B"]) for r in csv.DictReader(f, delimiter="\t")}
    with open(dest / "pages.tsv") as f:
        records = list(csv.DictReader(f, delimiter="\t"))
    with open(dest / "sensitivity.tsv", "w", newline="") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow(
            "reading metric sheets n expected1 expected4 delta_pp min_drop_sheet max_drop_sheet bootstrap_low bootstrap_high".split()
        )
        for file in PINS:
            tag = file[:2]
            _, d = parse(src / file)
            groups = defaultdict(list)
            for rec in records:
                if rec["reading"] != tag:
                    continue
                p = rec["page"]
                lines = d[p]
                c = [0] * 9
                for l, words in lines.items():
                    if not set(range(l - 4, l)) <= lines.keys():
                        continue
                    a, b = lines[l - 1], lines[l - 4]
                    for w in words:
                        if len(w) < 2:
                            continue
                        c[0] += 1
                        c[1] += w in a
                        c[2] += w in b
                        if len(w) < 4:
                            continue
                        x, y = [any(distance(w, v) == 1 for v in q) for q in (a, b)]
                        c[3] += 1
                        c[4] += x
                        c[5] += y
                        if w in a or w in b:
                            continue
                        c[6] += 1
                        c[7] += x
                        c[8] += y
                        groups["clean4"].append((sheet[p], 1, x, y))
                        m = matched(w, a, b)
                        if m:
                            groups["balanced"].append((sheet[p], 1, *m))
                assert c == list(map(int, list(rec.values())[4:])), (p, c)
            for metric, arr in groups.items():
                bucket = defaultdict(list)
                for k, *v in arr:
                    bucket[k].append(v)
                r = [total(v) for v in bucket.values()]
                obs = total(r)
                drop = [delta(total(r[:j] + r[j + 1 :])) * 100 for j in range(len(r))]
                rng = random.Random(104)
                boot = sorted(
                    100 * delta(total(rng.choices(r, k=len(r)))) for _ in range(4999)
                )
                out.writerow(
                    [
                        tag,
                        metric,
                        len(r),
                        *[
                            round(x, 5)
                            for x in (
                                *obs,
                                100 * delta(obs),
                                min(drop),
                                max(drop),
                                boot[124],
                                boot[4874],
                            )
                        ],
                    ]
                )


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
