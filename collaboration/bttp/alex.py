"""Read-only V6 companion. Run after audit.py. No upstream writes or training changes."""

from pathlib import Path
import collections, csv, hashlib, os, random, re, types, json, subprocess
from collections import Counter

os.chdir(Path(__file__).resolve().parent)
root = Path("model")
root.mkdir(exist_ok=True)
base = "https://raw.githubusercontent.com/alxbouchard/voynich-research/816e49d80f5451d258511b551060feb070ea9d41/research/"


def checked(f, h):
    p = root / f
    if not p.exists():
        url = (
            base
            + (
                "2026-12-26-debuts-de-ligne/"
                if f == "debuts.py"
                else "2026-12-19-fabrication/"
            )
            + f
        )
        subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(p)], check=True)
        if f.endswith(".json"):
            p.write_bytes(p.read_bytes().rstrip() + b"\n")
    if hashlib.sha256(p.read_bytes()).hexdigest() != h:
        raise ValueError(f)


for pair in Path("model.sha256").read_text().splitlines():
    h, f = pair.split()
    checked(f, h)


def defs(file, start, end, **deps):
    s = (root / file).read_text()
    env = dict(collections=collections, random=random, re=re, os=os, **deps)
    exec(s[s.index(start) : s.index(end)], env)
    return types.SimpleNamespace(**env)


D = defs("debuts.py", "SIGNES =", "def chaine2", RACINE=".")
F1 = defs("fabriquer.py", "RETOUCHES =", "def section(")
F3 = defs("fabriquer3.py", "SIGNES =", "F1.retoucher")
M = defs("fabriquer4.py", "SIGNES =", "def mesurer", D=D, F1=F1, F3=F3)
R = json.loads((root / "REGLAGES6_A.json").read_text())
src = Path("ZL3b-n.txt")
if (
    hashlib.sha256(src.read_bytes()).hexdigest()
    != "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc"
):
    raise ValueError("ZL")
names = re.findall(r"^<(f\w+)>\s+<!", src.read_text("latin1"), re.M)
pages = D.lire(str(src))
layouts = {}
observed = {}
for f, p in zip(names, pages, strict=True):
    L = [(flag, w) for flag, w in p["lignes"] if any(w)]
    if p["langue"] in "AB" and len(L) >= 2:
        layouts[f] = [(sum(bool(x) for x in w), flag) for flag, w in L]
        observed[f] = [[x or "?" for x in w] for _, w in L]


def prepare(lang):
    group = [(n, p) for n, p in zip(names, pages) if p["langue"] == lang]
    D.lire = lambda _: [p for _, p in group]
    mep, res, _, mq = M.section(lang, R["reserve"])
    ids = [n for n, p in group if n in layouts]
    assert [layouts[n] for n in ids] == mep
    F3.CHAINE.clear()
    F3.CHAINE.update(F3.apprendre(res))
    return ids, mep, res, mq


from panel import score, faces, sheets

assert len(faces) == 110 and len(sheets) == 26 and set(faces) <= observed.keys()
seeds = range(301, 331)
sims = {i: {} for i in seeds}
for lang in "AB":
    ids, mep, res, mq = prepare(lang)
    for seed in seeds:
        fake = M.fabriquer(mep, res, R, mq, seed)
        for f, page in zip(ids, fake, strict=True):
            if f not in faces:
                continue
            assert list(map(len, page)) == [a for a, b in layouts[f]]
            restored = []
            for w, old in zip(page, observed[f], strict=True):
                it = iter(w)
                restored.append([next(it) if x != "?" else "?" for x in old])
            sims[seed][f] = restored
with open("alex.tsv", "w", newline="") as h:
    out = csv.writer(h, delimiter="\t", lineterminator="\n")
    out.writerow(
        [
            "seed",
            "sheets_any_shared_pair",
            "both_pairs_pages",
            "chol_chol_daiin",
            "page_triple_repeats",
            "adjacent_lines_any_triple",
            "chol_x3",
            "daiin_qotchy_qotor",
            "two_target_hits_same_page",
        ]
    )
    out.writerow(["observed", *score(observed)])
    for i, p in sims.items():
        out.writerow([i, *score(p)])

from panel import ranks

ranks("zipf6.tsv", {"ZL": observed, **sims})
