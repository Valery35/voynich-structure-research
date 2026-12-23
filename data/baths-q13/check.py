"""Recompute descriptive counts from the published manual annotations."""
import csv
from itertools import combinations
from pathlib import Path

with Path(__file__).with_name("figures.tsv").open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file, delimiter="\t"))
assert len({r["id"] for r in rows}) == len(rows) == 38
for r in rows:
    assert r["ABC"] == r["band"] + r["elbow"] + r["reach"]
tests = {
    "same row": lambda a, b: a.rsplit("-", 1)[0] == b.rsplit("-", 1)[0],
    "different sides": lambda a, b: a[:3] != b[:3],
    "different leaves": lambda a, b: a[:2] != b[:2],
}
for name, keep in tests.items():
    pairs = [(a["ABC"], b["ABC"]) for a, b in combinations(rows, 2)
             if keep(a["id"], b["id"])]
    for n in (3, 2):
        matches = sum(a[:n] == b[:n] for a, b in pairs)
        print(name, "ABC"[:n], matches, "/", len(pairs), f"{matches/len(pairs):.1%}")
