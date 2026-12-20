"""Issue 25. Rerun the existing 502 setting in an isolated work directory."""

import panel
import os, sys, shutil, tempfile, csv, collections
from pathlib import Path

here = Path(__file__).resolve().parent
src = here.parents[1] / "experiments/501-503/phase502"


books = {}


def score(corp, version):
    c = collections.Counter()
    for (g, t, h, f), page in corp.items():
        if g != "B":
            continue
        for _, w in page:
            for end, k, pref in blocks.events([(False, w)]):
                if end in ["n", "l"]:
                    c[end, pref] += 1

    def gap(pref):
        return 100 * (c["n", pref] / N - c["l", pref] / L)

    N = sum(c["n", p] for p in ["o", "qo", "-"])
    L = sum(c["l", p] for p in ["o", "qo", "-"])
    tri = collections.Counter(
        tuple(w[i : i + 3])
        for (g, t, h, f), page in corp.items()
        if g == "B"
        for _, w in page
        for i in range(len(w) - 2)
        if "?" not in w[i : i + 3]
    )
    byface = collections.defaultdict(list)
    for (_, _, _, f), page in corp.items():
        byface[f].extend(w for _, w in page)
    books[version] = byface
    assert all(byface[f] for f in panel.faces)
    return [
        version,
        sum(v for v in tri.values() if v >= 2),
        N,
        L,
        c["n", "o"],
        c["l", "o"],
        c["n", "qo"],
        c["l", "qo"],
        gap("o"),
        gap("qo"),
        gap("o") + gap("qo"),
        *panel.score(byface),
    ]


with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "phase502"
    path.mkdir()
    os.chdir(path)
    for x in ("inputs.sha256", "model.sha256"):
        shutil.copy(src / x, path)
    (path.parent / "phase432").mkdir()
    for name in ["ZL3b-n.txt", "IT2a-n.txt"]:
        shutil.copy(here / name, path.parent / "phase432")
    shutil.copytree(here / "model", path / "model")
    sys.path.insert(0, str(src))
    import blocks

    data = [score(blocks.P, "ZL"), score(blocks.corpus("IT2a"), "IT")]
    expected = {
        int(r["seed"]): int(r["repeat"])
        for r in csv.DictReader(
            open(src / "runs.csv", encoding="utf-8-sig"), delimiter=";"
        )
        if (r["mode"], r["size"], r["per1000"], r["group"], r["length"])
        == ("group", "4", "10", "B", "3")
    }
    for seed in range(501, 513):
        book, _ = blocks.make(("group", 4, 10, seed))
        row = score(book, seed)
        assert row[1] == expected[seed], (seed, row, expected[seed])
        data.append(row)
    os.chdir(here)
with open("split502.tsv", "w", newline="") as h:
    out = csv.writer(h, delimiter="\t", lineterminator="\n")
    out.writerow(
        "source B_repeated n l n_o l_o n_qo l_qo o_pp qo_pp combined_pp".split()
        + panel.fields
    )
    out.writerows(data)
panel.ranks("zipf502.tsv", books)
