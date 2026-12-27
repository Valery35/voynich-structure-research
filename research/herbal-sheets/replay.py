"""ASTRA. Replay organ matches from the original Kim Svedberg archive.
Python 3.9+, standard library. Run python replay.py [Voynich_98_Evidence.zip]
The output CSV covers all 134 drawings. No image recognition or author attribution.
"""
import csv
import hashlib
import io
import math
import sys
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path

URL = "https://raw.githubusercontent.com/Svedkim/Voynich-research-2026/820132e8ae2a1812ee92c73967575d778bd74744/EXPLORATORY/2026-12-26_HERBAL_98/Voynich_98_Evidence.zip"
DIGEST = "f10c6ddfe5447a4dcb196e6064523bdad68f0cfa1f5a146365315d5ebc01dc3a"
raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else urllib.request.urlopen(URL, timeout=90).read()
if hashlib.sha256(raw).hexdigest() != DIGEST:
    raise ValueError("Check archive version before scoring")
archive = zipfile.ZipFile(io.BytesIO(raw))

def read(*names):
    result = {}
    for name in names:
        lines = archive.read(name + ".psv").decode("utf-8-sig").splitlines()
        for key, *fields in csv.reader(lines, delimiter="|"):
            result[key] = fields
    return result

large = read("large")
small = read("ph1", "ph2")
position = read("loc1", "loc2")
assert len(large) == 134 and len(small) == 239 and small.keys() == position.keys()
p51 = {k for k, v in position.items() if v[0] in {"f100r", "f100v", "f101r", "f101v"}}
assert len(p51) == 86
colours = {"red", "gold", "blue", "white", "dark"}
out = csv.writer(sys.stdout)
out.writerow(["drawing", "colour", "organ", "best_ids", "P51_vote"])
for colour in (True, False):
    for col, organ in enumerate(("root", "leaf", "flower")):
        def tags(fields):
            return set(fields[col].split()) - {"0"} - (set() if colour else colours)
        big = {k: tags(r) for k, r in large.items()}
        little = {k: tags(r) for k, r in small.items()}
        counts = Counter(t for group in (big, little) for row in group.values() for t in row)
        weights = {t: 1 + math.log(374 / (count + 1)) for t, count in counts.items()}
        def weight(row):
            return sum(weights[t] for t in sorted(row))
        for page, x in big.items():
            scores = {k: 2 * weight(x & y) / (weight(x) + weight(y) + 1e-10)
                      for k, y in little.items()}
            top = max(scores.values())
            ids = sorted((k for k, v in scores.items() if top > 0 and v == top), key=int)
            vote = len(set(ids) & p51) / len(ids) if ids else 0
            out.writerow([page, int(colour), organ, " ".join(ids), vote])
