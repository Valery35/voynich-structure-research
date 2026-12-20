"""Whole P0 corpus, split commas, omit fields other than plain a-z. Descriptive only."""

import re, csv, math, statistics
from collections import Counter
from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
with open("zipf.tsv", "w", newline="") as h:
    out = csv.writer(h, delimiter="\t", lineterminator="\n")
    out.writerow(
        "version tokens types rank word count first_over_rank slope_10_200".split()
    )
    for s in ["ZL3b-n.txt", "IT2a-n.txt"]:
        c = Counter()
        for row in Path(s).read_text("latin1").splitlines():
            m = re.match(r"<f\w+\.\d+,.P0>\s+(.+)", row)
            if not m:
                continue
            text = re.sub("<[^>]*>", "", m[1].replace("<->", "."))
            c.update(w for w in re.split("[.,]", text) if re.fullmatch("[a-z]+", w))
        order = sorted(c, key=lambda x: (-c[x], x))
        slope = statistics.linear_regression(
            [math.log(i) for i in range(10, 201)],
            [math.log(c[order[i - 1]]) for i in range(10, 201)],
        ).slope
        for i, w in enumerate(order[:200], 1):
            out.writerow(
                [
                    s,
                    c.total(),
                    len(c),
                    i,
                    w,
                    c[w],
                    round(c[order[0]] / i, 2),
                    round(slope, 5),
                ]
            )
