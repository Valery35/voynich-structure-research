"""Offline v0.3.0 checks."""

from pathlib import Path
import hashlib, csv, re
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]


def rows(p):
    with (root / p).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


for entry in (root / "results/SHA256SUMS-third").read_text().splitlines():
    sha, name = entry.split("  ", 1)
    data = (root / name).read_bytes().replace(b"\r\n", b"\n")
    assert hashlib.sha256(data).hexdigest() == sha, name
    rr = list(csv.reader(data.decode().splitlines(), delimiter="\t"))
    assert len(rr) > 1 and all(len(r) == len(rr[0]) for r in rr), name
for lang in ["en", "ru"]:
    guide = (root / f"research/{lang}/third.md").read_text()
    assert list(map(int, re.findall(r"^\|\[?(\d+)", guide, re.M))) == list(
        range(72, 105)
    )
    ElementTree.parse(root / f"assets/lines-{lang}.svg")
for base in ("experiments/lines", "collaboration/swarm"):
    for p in (root / base).rglob("*.md"):
        for u in re.findall(r"\]\(([^)]+)\)", p.read_text()):
            assert u.startswith("https://") or (p.parent / u).exists(), (p, u)
a = rows("results/lines/forecast.tsv")
for t, n, g in [("ZL", 1860, 5.10), ("IT", 1989, 5.05)]:
    (r,) = [
        r
        for r in a
        if (r["tag"], r["test"], r["group"], r["metric"]) == (t, "next", "all", "mean")
    ]
    assert (
        int(r["n"]) == n
        and round(100 * (1 - float(r["mse1"]) / float(r["mse0"])), 2) == g
    )
for r in rows("collaboration/swarm/pilot/results/summary.tsv"):
    assert (
        abs(
            float(r["delta_pp"]) - 100 * (int(r["lag1"]) - int(r["lag4"])) / int(r["n"])
        )
        < 0.000006
    )
print("OK · stages 72–104, tables, bilingual links, charts and practice scores")
