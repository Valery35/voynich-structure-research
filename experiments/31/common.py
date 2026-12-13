import pandas as pd, numpy as np, collections as co, itertools as it, re
from pathlib import Path

V = ["ZL", "IT", "join"]


def read(n):
    return pd.read_table(n + ".tsv", keep_default_na=False)


def save(n, x):
    pd.DataFrame(x).to_csv(n + ".tsv", sep="\t", index=False, float_format="%.10g")


def load(v):
    t = read("tokens_" + v)
    t["s"] = t.Q * 100 + t.B
    t = t[t.word != ""].copy()
    fragments = []
    for i, (_, a) in enumerate(t.groupby(["page", "line", "seg"], sort=False)):
        f = a.iloc[0]
        w = a.word.tolist()
        st = "".join(w)
        assert len(a.s.unique()) == 1 and len(a.group.unique()) == 1
        assert (np.diff(a.index) == 1).all()
        b = np.cumsum(list(map(len, w)))[:-1].tolist()
        fragments.append(
            dict(
                id=i,
                s=int(f.s),
                page=f.page,
                line=int(f.line),
                pos=int(f.pos),
                g=f.group,
                L=f.group[1],
                hand=f.group[2],
                H=f.group[0] == "H",
                st=st,
                w=w,
                bd=a.bound.tolist()[1:],
                cuts=b,
                l=len(st),
            )
        )
    return fragments


def folds():
    t = read("tokens_ZL")
    a = [0] * 10
    assign = {}
    for s, n in sorted(
        t.groupby(100 * t.Q + t.B).size().items(), key=lambda z: (-z[1], z[0])
    ):
        k = int(np.argmin(a))
        a[k] += n
        assign[s] = k
    return assign


def scope(a, b):
    if a["s"] == b["s"] or "?" in (a["L"], b["L"]):
        return []
    if a["L"] != b["L"]:
        return ["AB", "herb"] if a["H"] and b["H"] else ["AB"]
    if a["L"] == "B" and a["hand"] != b["hand"]:
        return ["Bhands"]
    return []


SC = ["AB", "herb", "Bhands"]


def cut(st, b):
    return [st[i:j] for i, j in zip([0] + list(b), list(b) + [len(st)])]


def loc(a):
    return a["page"] + "." + str(a["line"])


def record(a, b, c):
    return " ".join(cut(a["st"][b:c], [k - b for k in a["cuts"] if b < k < c]))


if __name__ == "__main__":
    for v in V:
        A = load(v)
        print(v, len(A), sum(a["l"] for a in A))
        for l in (12, 16, 20, 24, 28, 32):
            d = co.defaultdict(list)
            m = co.Counter()
            for a in A:
                for j in range(a["l"] - l + 1):
                    k = a["st"][j : j + l]
                    for u in d[k]:
                        m.update(scope(u, a))
                    d[k].append(a)
            print(l, m)
