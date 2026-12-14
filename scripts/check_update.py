"""Offline checks for the second research report."""

from pathlib import Path
import csv, sys, hashlib, re

root = Path(__file__).resolve().parents[1]
folder = root / "results/update"
for line in (folder / "SHA256SUMS").read_text().splitlines():
    sha, name = line.split("  ", 1)
    raw = (folder / name).read_bytes().replace(b"\r\n", b"\n")
    assert hashlib.sha256(raw).hexdigest() == sha, name
    if "--rerun" in sys.argv and int(name.split("/")[0]) >= 68:
        assert raw == (root / "work/update" / name).read_bytes(), name


def rows(name):
    with (folder / name).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


p = rows("67/pairs.tsv")
assert (
    len(p) == 21
    and sum(int(i["hits_v"]) for i in p) == 100
    and sum(int(i["predicted_v"]) for i in p) == 253
)
p = rows("71/positions.tsv")
for t, total in [("ZL", 6529), ("IT", 6511)]:
    q = [
        r
        for r in p
        if r["source"] == t and r["hand"] == "all" and r["pattern"] in ("ey", "edy")
    ]
    assert sum(int(r["n"]) for r in q) == total and all(
        int(r["starts"]) == 0 for r in q
    )
p = [r for r in rows("70/frozen.tsv") if r["spacing"] == "guard"]
assert (
    sum(int(r["sites"]) for r in p) == 44430
    and sum(int(r["changes"]) for r in p) == 16704
)
for page in [root / "experiments/update/README.md", *root.glob("research/*/update.md")]:
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
        assert link.startswith("https://") or (page.parent / link).exists(), link
print("OK · update tables, reported counts and links")
