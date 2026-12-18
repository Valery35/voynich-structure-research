"""Recalculate the Quire 20 overview from paragraph counts (Python 3.9+)."""
import csv
from math import comb
from pathlib import Path
from statistics import median

def expected(rows):
    # Probability of at least one marked position under sampling without replacement.
    sizes = [int(x["slots"]) - int(x["unclear"]) for x in rows]
    n = sum(sizes)
    k = sum(int(x["endings"]) for x in rows)
    return sum(1 - comb(n-k, size) / comb(n, size) for size in sizes)

with Path(__file__).with_name("paragraphs.tsv").open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file, delimiter="\t"))
for reading in ("IT", "ZL"):
    group = [x for x in rows if x["reading"] == reading]
    sheets = sorted({x["sheet"] for x in group})
    mean = sum(expected([x for x in group if x["sheet"] == sheet]) for sheet in sheets)
    print(reading, len({x["page"] for x in group}), len(group),
          median(int(x["slots"]) for x in group),
          sum(int(x["endings"]) > 0 for x in group), round(mean, 1),
          sum(int(x["has_label"]) for x in group))
