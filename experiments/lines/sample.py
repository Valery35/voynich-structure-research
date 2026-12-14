"""Rebuild the stage 95 sample inherited by stage 104."""

import csv, re, hashlib
from pathlib import Path
from collections import defaultdict


def writer(f, header):
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(header.split())
    return w


pages = {}
with open("lines.tsv", "w", newline="") as f:
    out = writer(f, "tag page line hand currier original")
    for tag in ["ZL", "IT"]:
        blocks = defaultdict(list)
        with open("../tokens_" + tag + ".tsv") as inp:
            for row in csv.DictReader(inp, delimiter="\t"):
                p = row["page"]
                pages[p] = (row["Q"], row["B"])
                if (
                    row["word"]
                    and p != "fRos"
                    and not re.fullmatch("f(76|83|106|113)[rv]", p)
                ):
                    blocks[p, row["line"]].append(row)
        for (p, l), a in blocks.items():
            if len({r["seg"] for r in a}) != 1 or any(
                int(r["pos"]) != i for i, r in enumerate(a, 1)
            ):
                continue
            g = a[0]["group"]
            out.writerow([tag, p, l, g[-1], g[1], " ".join(r["word"] for r in a)])
with open("pages.tsv", "w", newline="") as f:
    w = writer(f, "page Q B")
    for p, (q, b) in pages.items():
        w.writerow([p, q, b])
