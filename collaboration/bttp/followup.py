"""Replication of the paired gap test (#23) and a partial line-initial recount (#32)."""

import re, csv, os, itertools
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)


def read(file):
    gaps = {}
    runs = []
    chain = []
    prev = None
    for row in Path(file).read_text("latin1").splitlines():
        m = re.match(r"<(f\w+)\.(\d+),(.P0)>\s+(.+)", row)
        if not m:
            continue
        f, n, kind, x = m.groups()
        n = int(n)
        if "<%>" in x:
            prev = None
            continue
        if x.count("<->") == 1:
            words = re.split("[.,]", re.sub("<[^>]*>", "", x.split("<->")[1]))
            if len(words) >= 2 and all(re.fullmatch("[a-z]+", v) for v in words[:2]):
                gaps[f, n] = words[:2]
        head = re.match(
            "cth|ckh|cph|cfh|ch|sh|iii|ii|eee|ee|[a-z]", re.sub("<[^>]*>", "", x)
        )
        if not head or kind == "=P0":
            prev = None
            continue
        if prev != (f, n - 1) or kind != "+P0":
            chain = []
            runs.append(chain)
        chain.append(head[0])
        prev = None if "<$>" in x else (f, n)
    for k in [1, 2]:
        matches = [a == b for run in runs for a, b in zip(run, run[k:])]
        print(file, k, sum(matches), len(matches))
    return gaps


Z = read("ZL3b-n.txt")
I = read("IT2a-n.txt")
rows = [[f, n, *v] for (f, n), v in Z.items() if I.get((f, n)) == v]
print(
    len(rows),
    len(set(r[0] for r in rows)),
    [sum(r[i][0] in "ktpf" for r in rows) for i in [2, 3]],
)
with open("paired.tsv", "w", newline="") as h:
    w = csv.writer(h, delimiter="\t", lineterminator="\n")
    w.writerow(["folio", "line", "W1", "W2"])
    w.writerows(rows)
assert len(rows) == 263 and len({r[0] for r in rows}) == 77
assert [sum(r[i][0] in "ktpf" for r in rows) for i in [2, 3]] == [0, 29]
