"""Recount stage 261 pairs from the derived f17v observations, offline."""
from itertools import combinations
from pathlib import Path
import csv


def count(rows, allow_boundary):
    matches = total = 0
    for (line, left, k), (other, previous, j) in combinations(rows, 2):
        if abs(line - other) < 2 or left == previous:
            continue
        if not allow_boundary and 0 in (left, previous):
            continue
        total += 1
        matches += k == j
    return matches, total


if __name__ == "__main__":
    with Path(__file__).with_name("f17v.tsv").open(encoding="utf-8") as source:
        data = list(csv.DictReader(source, delimiter="\t"))
    for tag in ("ZL", "IT"):
        rows = [(int(r["line"]), int(r["left_id"]), int(r["k"]))
                for r in data if r["reading"] == tag]
        for edge in (False, True):
            hits, n = count(rows, edge)
            print(tag, "boundary" if edge else "word", f"{hits}/{n}")
