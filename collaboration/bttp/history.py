from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv, re, subprocess, hashlib, time
from collections import Counter, defaultdict
from os import chdir

chdir(Path(__file__).resolve().parent)
P = {
    r[2]: int(r[1])
    for r in list(csv.reader(open("pages.tsv", encoding="utf-8-sig"), delimiter="\t"))[
        1:
    ]
    if r[0] == "ZL"
}


def grab(f):
    n = int(f[1:-1])
    name = "f%03d%s_tr.txt" % (n, f[-1])
    path = Path("parallel") / name
    url = "https://www.voynich.nu/q%02d/%s" % ((n - 1) // 8 + 1, name)
    if not path.exists():
        time.sleep(0.25)
        if subprocess.call(
            ["curl", "-fsSL", "--max-time", "15", "--retry", "1", url, "-o", str(path)]
        ):
            return f, url, "", None
    return (
        f,
        url,
        hashlib.sha256(path.read_bytes()).hexdigest(),
        path.read_text("latin1"),
    )


Path("parallel").mkdir(exist_ok=True)
R = []
seen = defaultdict(set)
refs = []
nmatch = 0
with ThreadPoolExecutor(4) as pool:
    for f, url, h, s in pool.map(grab, P):
        if not s:
            continue
        num = re.search(r"p(\d+) \(Stolfi\)", s)
        refs.append([f, url, h, P[f], int(num[1]) if num else ""])
        if num and int(num[1]) == P[f]:
            nmatch += 1
        for line in s.splitlines():
            m = re.match(r"<[^>]+;([A-Z])>\s+(.+)", line)
            if not m:
                continue
            tag, text = m.groups()
            seen[tag].add(f)
            words = re.split(
                r"[.\-=\s]+",
                re.sub(r"\{[^}]*\}", "", text).replace("!", "").replace(",", ""),
            )
            for i in range(len(words) - 2):
                if words[i : i + 2] == ["chol", "chol"] and words[i + 2] in (
                    "dain",
                    "daiin",
                ):
                    R.append((P[f], f, tag, words[i + 2], line))
for name, rows in [
    ("historical_sources", [["folio", "source", "sha256", "P", "Stolfi"]] + refs),
    ("historical_hits", [["P", "folio", "tag", "reading", "raw"]] + R),
]:
    with open(name + ".tsv", "w", encoding="utf-8-sig", newline="") as h:
        csv.writer(h, delimiter="\t", lineterminator="\n").writerows(rows)
print(len(refs), nmatch, {k: len(v) for k, v in seen.items()})
print(*R, sep="\n")
