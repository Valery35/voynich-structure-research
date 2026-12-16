"""Verify the published aggregates. Optional argument: stage 264 observations.tsv."""
import csv
import sys
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent

def read(path):
    with open(root / path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

counts = read("counts.tsv")
totals = {r["sample"]: int(r["total"]) for r in counts
          if r["hand"] == "all" and r["base"] == "*"}
assert totals == {"ZL": 4780, "IT": 5333, "both": 4467}
for r in counts:
    assert sum(int(r[k]) for k in ("an", "ain", "aiin", "aiiin")) == int(r["total"])
if len(sys.argv) > 1:
    z, i = Counter(), Counter()
    for r in read(Path(sys.argv[1]).resolve()):
        assert r["tag"] in ("ZL", "IT")
        key = tuple(r[k] for k in ("page", "line", "hand", "sheet", "field", "k"))
        (z if r["tag"] == "ZL" else i)[key] += 1
    observed = Counter()
    for tag, bag in [("ZL", z), ("IT", i), ("both", z & i)]:
        for (_, _, hand, _, base, k), n in bag.items():
            for h in (hand, "all"):
                for b in (base, "*"):
                    observed[tag, h, b, int(k)] += n
    published = Counter({(r["sample"], r["hand"], r["base"], k): int(r[col])
                         for r in counts for k, col in enumerate(("an","ain","aiin","aiiin"))})
    assert observed == published
    print("Stage 264 intersection verified")
phrases = [set(r["targets"].split(",")) for r in read("279-phrases.tsv")
           if r["phrase"] == "otaiin.otain" and r["page"] == "f72r1" and r["line"] == "9"]
assert len(phrases) == 2 and set.intersection(*phrases) == {"f78v.31","f86v5.3","f106v.29"}
labels = [r for r in read("283-roles.tsv") if r["kind"] == "L"]
assert len(labels) == 14 and sum(r["prefix"] == "ot" for r in labels) == 10
pred = read("283-forward.tsv")
assert len(pred) == 730
assert [sum(int(r[k]) > 0 for r in pred) for k in ("hits","baseline_hits")] == [39,37]
jars = read("282-vessels.tsv")
assert len(jars) == 18 and sum(bool(r["Q20"]) for r in jars) == 3
print("Summary checks passed")
