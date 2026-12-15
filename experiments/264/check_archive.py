"""Offline cross-check of the ASTRA 1.0.2 archive, using only Python's standard library."""
import csv
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
for language in ("en", "ru"):
    index = root / "research" / language / "stages.md"
    links = re.findall(r"^\| \[(\d+)\]\(([^)]+)\)", index.read_text(encoding="utf-8"), re.M)
    if sorted(int(number) for number, _ in links) != list(range(1, 265)):
        raise ValueError(f"{index}: missing or duplicate stage")
    for number, link in links:
        note = index.parent / link.split("#")[0]
        if not note.read_bytes().strip():
            raise ValueError(f"{index}: empty note for {number}")
    print(language, len(links), "stage links OK")

with (root / "results/v1/workshop.tsv").open(encoding="utf-8", newline="") as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
for tag, expected in [("ZL", ["69.7%", "67.2%"]), ("IT", ["69.3%", "66.2%"])]:
    scores = []
    sizes = []
    for model in ("field", "copy"):
        subset = [r for r in rows if r["tag"] == tag and r["model"] == model]
        if sorted(r["hand"] for r in subset) != list("12345"):
            raise ValueError(f"{tag}/{model}: expected one row per hand")
        counts = {r["hand"]: int(r["n"]) for r in subset}
        sizes.append(counts)
        hits = sum(counts[r["hand"]] * float(r["accuracy"]) for r in subset)
        scores.append(f"{hits / sum(counts.values()):.1%}")
    if sizes[0] != sizes[1] or scores != expected:
        raise ValueError(f"{tag}: check counts and accuracy {scores}")
    print(tag, "field", scores[0], "copy", scores[1])
