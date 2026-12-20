"""Additional published observations, tested separately from the V6 model."""

import re, csv, os, itertools
from collections import Counter, defaultdict
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)


def read(file):
    data = {}
    meta = {}
    for line in Path(file).read_text("latin1").splitlines():
        m = re.match(r"<(f\w+)>\s+<!(.+)>", line)
        if m:
            meta[m[1]] = dict(re.findall(r"\$(\w)=(\w)", m[2]))
        m = re.match(r"<(f\w+)\.(\d+),.(\w\w)>\s+(.+)", line)
        if not m:
            continue
        f, n, kind, x = m.groups()
        s = re.sub("<(?!->)[^>]*>", "", x)
        s = re.sub(r"\[([^]:]+):[^]]*\]", r"\1", s).replace("{", "").replace("}", "")
        chunks = [z.replace(",", ".").strip(".").split(".") for z in s.split("<->")]
        data[f, int(n)] = kind, "<%>" in x, "<$>" in x, chunks
    return data, meta


Z, meta = read("ZL3b-n.txt")
I, _ = read("IT2a-n.txt")
rows = [["edition", "check", "hits", "locations or details"]]


def put(k, v, d):
    rows.append([lab, k, v, d])


for lab, D in [("ZL", Z), ("IT", I)]:
    lines = {k: v for k, v in D.items() if v[0] == "P0"}
    for seq in [
        "chol chol chol",
        "shol kaiin shol kaiin",
        "cthor chol chor",
        "chol chor cthor",
        "chyty",
        "daiin qotchy qotor",
        "cthaiin",
        "ypal opal opaldaiin",
        "chol chol daiin",
    ]:
        loc = [
            f"{f}.{n}"
            for (f, n), (_, _, _, parts) in lines.items()
            for words in parts
            for j in range(len(words))
            if words[j : j + len(seq.split())] == seq.split()
        ]
        put(seq, len(loc), " ".join(loc))
    for w in ["cthaiin", "qotaiin"]:
        before = [
            f"{f}.{n}"
            for (f, n), (_, _, _, parts) in lines.items()
            for c in parts[:-1]
            if c[-1] == w
        ]
        put(w + " before gap", len(before), " ".join(before))
    for first in [False, True]:
        G = [
            (f, n, w)
            for (f, n), (_, start, _, parts) in lines.items()
            if start == first
            for w in parts[1:]
            if w and w[0]
        ]
        bad = [(f, n, w[0]) for f, n, w in G if w[0].startswith(tuple("ktpf"))]
        put(
            "ktpf after gap, opener=" + str(first),
            len(bad),
            str(len(G)) + " gaps " + str(bad),
        )
        good = [w for f, n, w in G if len(w) > 1]
        put(
            "ktpf second, opener=" + str(first),
            sum(w[1].startswith(tuple("ktpf")) for w in good),
            len(good),
        )
    L = {k: "".join(sum(v[3], [])) for k, v in D.items() if v[0] == "Lf"}
    put(
        "Lf ends in daiin",
        sum(s.endswith("daiin") for s in L.values()),
        str(len(L)) + " " + str({k: s for k, s in L.items() if s.endswith("daiin")}),
    )

    def transitions(D):
        prev = defaultdict(list)
        out = {}
        for (f, n), (kind, start, end, C) in D.items():
            if kind != "P0" or meta[f].get("Q") != "T":
                continue
            w = sum(C, [])
            if start:
                if prev[f]:
                    out[f, n] = (prev[f], w)
                prev[f] = []
            prev[f].append((n, w))
        return out

    J = transitions(Z)
    K = transitions(I)
    if lab == "IT":
        break
    for v in [True, False]:
        R = []
        for key in J.keys() & K.keys():
            a, b = J[key]
            c, d = K[key]
            if (
                any("qokl" in w for _, w in a) != v
                or any("qokl" in w for _, w in c) != v
            ):
                continue
            R.append(
                (
                    key,
                    "qokain" in b,
                    "qokain" in d,
                    [j for j, w in a if "qokl" in w],
                    a[-1][0],
                )
            )
        put(
            "ZL+IT Q20 after qokl=" + str(v),
            sum(x and y for _, x, y, _, _ in R),
            str(len(R))
            + " "
            + str(
                sorted(R)
                if v
                else [sum(x for _, x, *_ in R), sum(y for _, _, y, *_ in R)]
            ),
        )
with open("rules.tsv", "w", encoding="utf-8-sig", newline="") as h:
    csv.writer(h, delimiter="\t", lineterminator="\n").writerows(rows)
