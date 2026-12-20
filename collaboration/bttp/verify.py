"""Regression tests on the included tables. Does not fetch or execute external code."""

import os, csv, math, hashlib
from pathlib import Path
from statistics import mean

os.chdir(Path(__file__).resolve().parent)


def read(name):
    with open(name + ".tsv", encoding="utf-8-sig") as h:
        return list(csv.DictReader(h, delimiter="\t"))


for src in read("sources"):
    p = Path(src["file"])
    if p.exists():
        assert hashlib.sha256(p.read_bytes()).hexdigest() == src["sha256"], p
for v in ["ZL", "TT", "ZL-split", "IT"]:

    def data(name):
        return [r for r in read(name) if r["version"] == v]

    P = data("pages")
    S = data("sheets")
    assert len(P) == 110 and len(S) == 26
    assert {r["sheet"]: r["all common pairs"] for r in S if r["all common pairs"]} == {
        "B2": "chol daiin",
        "F2": "chol chol",
    }
    assert [int(r["P"]) for r in P if int(r["chol chol"]) * int(r["chol daiin"])] == [
        28,
        91,
        105,
        110,
    ]
    assert [r["longest chol run"] for r in P if r["sheet"] == "F2"] == list("2232")
    assert [
        (r["folio"], r["chol chol daiin"]) for r in P if int(r["chol chol daiin"])
    ] == [("f56v", "2")]
    repeated = [
        r
        for r in data("repeats")
        if len({x.split(".")[0] for x in r["locations within P2-P111"].split()})
        < len(r["locations within P2-P111"].split())
    ]
    assert [r["triple"] for r in repeated] == ["chol chol daiin"]
    assert math.isclose(float(data("controls")[1]["fraction"]), 1 / 15)
assert len(read("historical_sources")) == 110
assert [
    r["tag"]
    for r in read("historical_hits")
    if r["folio"] == "f47v" and r["reading"] == "daiin"
] == ["F"]
assert (
    len(read("paired")) == 263
    and sum(r["W2"][0] in "ktpf" for r in read("paired")) == 29
)
v6 = read("alex")[1:]
m = read("split502")[2:]
assert len(v6) == 30 and len(m) == 12
assert all(int(r["sheets_any_shared_pair"]) == 0 for r in v6 + m)
assert round(mean(int(r["B_repeated"]) for r in m), 2) == 239.42
for r in read("split502"):
    for term in ("o", "qo"):
        assert math.isclose(
            100
            * (int(r["n_" + term]) / int(r["n"]) - int(r["l_" + term]) / int(r["l"])),
            float(r[term + "_pp"]),
        )
print("OK: 110 faces, 26 sheets, historical readings, paired gaps, V6 and ASTRA-502")
