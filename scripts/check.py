"""Offline release checks. No external packages or network access required."""

import csv
import hashlib
from pathlib import Path
import re
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]


def select(path, **filters):
    with (root / "results" / (path + ".tsv")).open(encoding="utf-8") as f:
        match = [
            r
            for r in csv.DictReader(f, delimiter="\t")
            if all(r[k] == v for k, v in filters.items())
        ]
    assert len(match) == 1, (path, filters)
    return match[0]


for line in (root / "results/SHA256SUMS").read_text().splitlines():
    expected, name = line.split("  ", 1)
    raw = (root / name).read_bytes().replace(b"\r\n", b"\n")
    assert hashlib.sha256(raw).hexdigest() == expected, name
    rows = list(csv.reader(raw.decode().splitlines(), delimiter="\t"))
    assert len(rows) > 1 and all(len(r) == len(rows[0]) for r in rows), name
for lang in ["ru", "en"]:
    p = root / "research" / lang
    assert len(list(p.glob("0*.md"))) == 4
    assert len(re.findall(r"^\| (?:\[)?\d+", (p / "index.md").read_text(), re.M)) == 44
    ElementTree.parse(root / "assets" / f"order-{lang}.svg")
for page in [
    *root.glob("*.md"),
    *root.glob("stories/startup*.md"),
    *root.glob("stories/play*.md"),
    *root.glob("research/*/*.md"),
    root / "results/README.md",
    root / "data/README.md",
]:
    for target in re.findall(r"\]\(([^)]+)\)", page.read_text()):
        if not target.startswith("https://"):
            name, _, anchor = target.partition("#")
            dest = page.parent / name if name else page
            assert dest.exists(), (page, target)
            if anchor and dest.name.startswith("startup"):
                assert dest.read_text().count(f'id="{anchor}"') == 1, (page, target)
assert int(select("31/spacing", ver="ZL", subset="all", model="state2")["tp"]) == 25864
assert (
    round(
        float(
            select("41/boundary", tag="ZL", prefix="d", ctrl="main", rule="left")["est"]
        )
        * 100,
        1,
    )
    == 88.8
)
assert int(select("42/letters", tag="ZL", group="all", letter="q")["start"]) == 5168
assert (
    int(select("43/summary", tag="ZL", mode="full", mark="q", group="all")["n"]) == 4126
)
for name, delta in zip(["caesar", "herbal", "ZL", "IT"], [5.19, 14.17, 0.14, 0.05]):
    r = select("44/scores", name=name, mode="strict", lag="1", metric="order")
    assert round((float(r["obs"]) - float(r["null"])) * 100, 2) == delta
for name, num in [("empty", 5), ("message", 7)]:
    with (root / "results/44/key_trials.tsv").open() as f:
        rr = [
            int(r["anyHolm05"])
            for r in csv.DictReader(f, delimiter="\t")
            if r["kind"] == name
        ]
    assert len(rr) == 200 and sum(rr) == num
print(
    "OK: checksums, tables, bilingual indexes, local links, charts and selected findings"
)

import runpy
runpy.run_path(str(root / "scripts/check_update.py"))
runpy.run_path(str(root / "scripts/check_third.py"))
