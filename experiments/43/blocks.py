import csv, random, statistics as st
from collections import Counter, defaultdict
from itertools import groupby
import numpy as np
from pathlib import Path


def save(name, rows):
    with open(name + ".tsv", "w") as f:
        t = csv.DictWriter(
            f, fieldnames=rows[0].keys(), delimiter="\t", lineterminator="\n"
        )
        t.writeheader()
        t.writerows(rows)


def read(tag="ZL"):
    data = list(csv.DictReader(open("tokens_" + tag + ".tsv"), delimiter="\t"))
    out = []
    for key, rows in groupby(
        data, lambda t: (t["page"], t["unit"], t["seg"], t["group"])
    ):
        for valid, c in groupby(rows, lambda t: bool(t["word"])):
            if not valid:
                continue
            lines = [list(v) for k, v in groupby(c, lambda t: t["line"])]
            out.append(lines)
    return out


def other(m):
    return "d" if m == "q" else "q"


def positions(s, c):
    return [i for i, x in enumerate(s) if x == c]


def collect(data):
    a = {"q": [], "d": []}
    for lines in data:
        w = [t for l in lines for t in l]
        s = "".join(t["word"] for t in w)
        coord = [(r, k) for r, t in enumerate(w) for k in range(len(t["word"]))]
        t = w[0]
        page = t["page"]
        g = t["group"]
        sheet = int(t["Q"]) * 100 + int(t["B"])
        for m in "qd":
            idx = positions(s, m)
            for i, j in zip(idx, idx[1:]):
                u, k = coord[i]
                v, z = coord[j]
                b = s[i:j]
                p = positions(b, other(m))
                a[m].append(
                    dict(
                        mark=m,
                        hand=int(g[2]),
                        lang=g[1],
                        sheet=sheet,
                        page=page,
                        line=int(w[u]["line"]),
                        pos=int(w[u]["pos"]),
                        char=k + 1,
                        line2=int(w[v]["line"]),
                        pos2=int(w[v]["pos"]),
                        char2=z + 1,
                        block=b,
                        L=j - i,
                        K=len(p),
                        left=p,
                        right=[j - i - x for x in reversed(p)],
                        firstSpan=len(w[u]["word"]) - k,
                        lastSpan=z if z else len(w[v - 1]["word"]),
                    )
                )
    return a


def subsets(t):
    yield "all", t
    for h in range(1, 6):
        yield str(h), [r for r in t if r["hand"] == h]
    for g in "AB":
        yield g, [r for r in t if r["lang"] == g]


def report():
    stats = []
    lens = []
    freq = []
    peaks = []
    examples = []
    for tag in ["ZL", "IT"]:
        data = read(tag)
        arr = collect(data)
        save(
            "blocks_" + tag,
            [
                {
                    **r,
                    "left": ",".join(map(str, r["left"])),
                    "right": ",".join(map(str, r["right"])),
                }
                for t in arr.values()
                for r in t
            ],
        )
        for mode in ["full", "line"]:
            for m, v in arr.items():
                u = [r for r in v if mode == "full" or r["line"] == r["line2"]]
                d = defaultdict(set)
                h = defaultdict(set)
                c = Counter(r["block"] for r in u)
                for r in u:
                    d[r["block"]].add(r["sheet"])
                    h[r["block"]].add(r["hand"])
                for b, n in c.most_common():
                    if n > 1:
                        examples.append(
                            dict(
                                tag=tag,
                                mode=mode,
                                mark=m,
                                block=b,
                                length=len(b),
                                n=n,
                                hands=",".join(map(str, sorted(h[b]))),
                                sheets=len(d[b]),
                            )
                        )
                for group, t in subsets(u):
                    if not t:
                        continue
                    labels = dict(tag=tag, mode=mode, mark=m, group=group)
                    l = [r["L"] for r in t]
                    n = len(l)
                    lc = Counter(l)
                    bk = Counter(r["block"] for r in t)
                    stats.append(
                        dict(
                            **labels,
                            n=n,
                            pages=len({r["page"] for r in t}),
                            sheets=len({r["sheet"] for r in t}),
                            mean=round(st.mean(l), 3),
                            median=st.median(l),
                            p25=np.quantile(l, 0.25),
                            p75=np.quantile(l, 0.75),
                            p90=np.quantile(l, 0.90),
                            max=max(l),
                            modal=lc.most_common(1)[0][0],
                            modeN=max(lc.values()),
                            types=len(bk),
                            repeat=sum(x > 1 for x in bk.values()),
                            otherSheet=sum(len(d[r["block"]]) > 1 for r in t),
                            otherHand=sum(len(h[r["block"]]) > 1 for r in t),
                            K0=sum(r["K"] == 0 for r in t),
                            K1=sum(r["K"] == 1 for r in t),
                            K2=sum(r["K"] == 2 for r in t),
                            K3plus=sum(r["K"] >= 3 for r in t),
                            totalInternal=sum(r["K"] for r in t)
                        )
                    )
                    for ll, nl in sorted(lc.items()):
                        lens.append(dict(**labels, L=ll, count=nl))
                    for minL in [1, 15]:
                        tt = [r for r in t if r["L"] >= minL]
                        for side in ["left", "right"]:
                            for z in range(1, 21):
                                elig = [r for r in tt if r["L"] > z]
                                if not elig:
                                    continue
                                hits = [r for r in elig if z in r[side]]
                                count = len(hits)
                                expected = sum(r["K"] / (r["L"] - 1) for r in elig)
                                freq.append(
                                    dict(
                                        **labels,
                                        minL=minL,
                                        side=side,
                                        offset=z,
                                        n=len(elig),
                                        count=count,
                                        rate=round(count / len(elig), 6),
                                        uniform=round(expected, 3),
                                        inEdgeToken=sum(
                                            (
                                                z < r["firstSpan"]
                                                if side == "left"
                                                else z <= r["lastSpan"]
                                            )
                                            for r in hits
                                        ),
                                        dy=sum(
                                            r["block"][
                                                z if side == "left" else -z :
                                            ].startswith("dy")
                                            for r in hits
                                        )
                                    )
                                )
                                if minL == 1 and group == "all" and z <= 10:
                                    patt = Counter(
                                        (
                                            r["block"][: z + 2]
                                            if side == "left"
                                            else r["block"][-z:]
                                        )
                                        for r in hits
                                    )
                                    for pat, num in patt.most_common(5):
                                        peaks.append(
                                            dict(
                                                **labels,
                                                side=side,
                                                offset=z,
                                                fragment=pat,
                                                count=num
                                            )
                                        )
    save("summary", stats)
    save("lengths", lens)
    save("profiles", freq)
    save("motifs", peaks)
    save("repeats", examples)


if __name__ == "__main__":
    report()
