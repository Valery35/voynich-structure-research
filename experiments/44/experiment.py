from collections import Counter, defaultdict
from pathlib import Path
from itertools import groupby
import csv, random, math, hashlib, subprocess, io, sys
import numpy as np


def save(name, rows):
    with open(name + ".tsv", "w") as f:
        t = csv.DictWriter(
            f, fieldnames=rows[0].keys(), delimiter="\t", lineterminator="\n"
        )
        t.writeheader()
        t.writerows(rows)


def read(tag="ZL"):
    out = []
    num = 0
    for key, g in groupby(
        csv.DictReader(open("tokens_" + tag + ".tsv"), delimiter="\t"),
        lambda t: (t["page"], t["seg"], t["line"], t["group"]),
    ):
        num += 1
        for t in g:
            if not t["word"]:
                num += 1
                continue
            out.append(
                dict(
                    page=t["page"],
                    row=int(t["line"]),
                    pos=int(t["pos"]),
                    sheet=100 * int(t["Q"]) + int(t["B"]),
                    hand=int(t["group"][2]),
                    lang=t["group"][1],
                    line=num,
                    w=t["word"],
                )
            )
    return out


def substitute(data, name):
    x = Path(name + ".txt").read_text().split()
    assert len(x) == len(data)
    lex = [w for w, n in Counter(t["w"] for t in data).most_common()]
    ntypes = len(set(x))
    for w in list(lex):
        if len(lex) >= ntypes:
            break
        lex.append(w + "zz")
    assert len(set(lex)) == len(lex)
    key = dict(zip([w for w, n in Counter(x).most_common()], lex))
    rev = {v: k for k, v in key.items()}
    assert [rev[key[w]] for w in x] == x
    save("dictionary_" + name, [dict(source=k, code=v) for k, v in key.items()])
    return [dict(t, w=key[w]) for t, w in zip(data, x)]


def label(w, mode):
    if mode == "page":
        return ()
    if mode == "length":
        return (len(w), *label(w, "edge"))
    if mode == "longedge":
        return label(w, "strict")[1:]
    if mode == "strict":
        return (
            len(w),
            w[:2] if w[:2] in ("qo", "sh", "ch") else w[0],
            next((u for u in ["iin", "ey", "dy"] if w.endswith(u)), w[-1]),
        )
    return (w[0], "dy" if w.endswith("dy") else w[-1])


def buckets(data, mode):
    d = defaultdict(list)
    for i, t in enumerate(data):
        if mode == "line":
            k = t["line"], label(t["w"], "edge")
        else:
            k = t["page"], label(t["w"], mode)
        d[k].append(i)
    return list(d.values())


def encode(data, mode):
    ids = {}
    z = [-1] * len(data)
    nb = 0
    cap = 0
    for g, group in enumerate(buckets(data, mode)):
        for i in group:
            z[i] = g
        c = Counter(data[i]["w"] for i in group)
        if len(c) > 1:
            nb += len(group)
        cap += math.log2(
            math.factorial(len(group))
            // math.prod(math.factorial(k) for k in c.values())
        )
    inp = "".join(
        "%s %s %s %s\n"
        % (ids.setdefault(t["w"], len(ids) + 1), t["sheet"], t["line"], z[i])
        for i, t in enumerate(data)
    )
    return inp, nb, cap


def simulate(data, name, mode, R=999):
    inp, nb, cap = encode(data, mode)
    r = subprocess.run(
        ["./engine", str(R)]
        + (
            [str(6154 / 19190 if name == "ZL" else 6312 / 19301)]
            if mode == "partial"
            else []
        ),
        text=True,
        input=inp,
        check=True,
        capture_output=True,
    )
    raw = np.loadtxt(io.StringIO(r.stdout), skiprows=1, dtype=int).reshape(-1, 2, 7)
    rows = []
    for j in [0, 1]:
        _, lag, moved, n, f, h, eq = raw[:, j, :].T
        for metric, t in [
            ("order", f - h),
            ("direct", f),
            ("reverse", h),
            ("same", eq),
        ]:
            val = t / n
            ref = val[1:]
            sd = ref.std()
            rows.append(
                dict(
                    name=name,
                    mode=mode,
                    lag="1" if j == 0 else "2-4",
                    metric=metric,
                    words=len(data),
                    movable=nb,
                    meanMoved=np.mean(moved[1:]),
                    bits=cap,
                    n=n[0],
                    count=t[0],
                    obs=val[0],
                    null=ref.mean(),
                    low=np.quantile(ref, 0.025),
                    high=np.quantile(ref, 0.975),
                    z=(val[0] - ref.mean()) / sd if sd else 0,
                    p=(1 + sum(t[1:] >= t[0])) / (1 + R),
                    pLow=(1 + sum(t[1:] <= t[0])) / (1 + R),
                    holm="",
                )
            )
    a, b = sorted(
        [row for row in rows if row["metric"] == "order"], key=lambda x: x["p"]
    )
    a["holm"] = min(1, a["p"] * 2)
    b["holm"] = max(a["holm"], b["p"])
    print(
        name,
        mode,
        nb,
        round(cap),
        [
            (
                r["lag"],
                round(100 * r["obs"], 3),
                round(100 * r["null"], 3),
                round(r["z"], 2),
                r["holm"],
            )
            for r in rows
            if r["metric"] == "order"
        ],
        flush=True,
    )
    return rows


if __name__ == "__main__":
    subprocess.run(
        ["g++", "-std=c++17", "-O3", "engine.cpp", "-o", "engine"], check=True
    )
    data = read()
    allrows = []
    for name in ["caesar", "herbal", "ZL", "IT"]:
        t = substitute(data, name) if name in ["caesar", "herbal"] else read(name)
        for mode in ["edge", "strict", "page", "line"]:
            allrows.extend(simulate(t, name, mode))
            save("scores", allrows)
