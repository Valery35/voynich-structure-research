from base import *

plain = "abcdefghijklmnopqrstuvwxyz"


def compare(a, b, x, z):
    m = Matched(a, Y=x)
    t = Matched(b, Y=z)
    beta = m.diff / (m.X.var(0) + 0.03)
    score = (z @ beta).round(9)
    r = pd.Series(score).groupby(b.grp).rank().values
    n = t.n[t.g]
    return (r - (n + 1) / 2) / n, score


def matrices(u):
    left = u.L1.str[-1]
    return {
        "L": np.stack([feats(w) for w in u.L1]),
        "R": np.stack([feats(w) for w in u.R1]),
        "last": np.stack([left.eq(c) for c in plain], axis=1).astype(float),
        "lastY": left.eq("y").to_numpy(float)[:, None],
        "len": u.L1.str.len().clip(upper=10).values[:, None],
    }


def run():
    stats = []
    data = []
    letters = []
    for tag in ["ZL", "IT", "join"]:
        for p in "dsyq":
            x = pool(tag, p)
            for ctrl in [
                "main",
                "exact",
                "firm",
                "longleft",
                "noaiin",
                "middle",
                "far",
                "noecho",
                "atleast2",
            ]:
                if tag != "ZL" and ctrl != "main":
                    continue
                u = x[(x.L1 != "") & (x.R1 != "")]
                if ctrl == "longleft":
                    u = u[u.L1.str.len() >= 3]
                if ctrl == "atleast2":
                    u = u[u.L1.str.len() >= 2]
                if ctrl == "middle":
                    u = u[(u.pos >= 3) & (u.R1edge == 0)]
                if ctrl == "far":
                    u = (
                        u[(u.L2 != "") & (u.R2 != "")]
                        .copy()
                        .assign(L1=lambda t: t.L2, R1=lambda t: t.R2)
                    )
                if ctrl == "noecho":
                    u = u[
                        ~(
                            u.L1.eq(u.base)
                            | u.R1.eq(u.base)
                            | u.L1.eq(u.prefix + u.base)
                            | u.R1.eq(u.prefix + u.base)
                        )
                    ]
                a = sample(u[u.subset == "train"], "L1", ctrl)
                b = sample(u[u.subset == "test"], "L1", ctrl)
                if len(b) < 2 or len(a) < 2:
                    continue
                t = matrices(a)
                v = matrices(b)
                scores = {}
                result = {}
                for k in t:
                    result[k], scores[k] = compare(a, b, t[k], v[k])
                result["diff"] = result["L"] - result["R"]
                arr = np.stack(list(result.values()), axis=1)
                m = Matched(b, Y=arr)
                sim = m.permute(4999)
                m.summary(999)
                for i, k in enumerate(result):
                    base = 0 if k == "diff" else 0.5
                    stats.append(
                        dict(
                            tag=tag,
                            prefix=p,
                            ctrl=ctrl,
                            rule=k,
                            n=len(b),
                            n0=sum(m.a == 0),
                            n1=sum(m.a == 1),
                            bases=b.base.nunique(),
                            groups=len(m.n),
                            sheets=len(m.bynames),
                            est=m.diff[i] + base,
                            low=m.lo[i] + base,
                            high=m.hi[i] + base,
                            p=(1 + sum(sim[:, i] >= m.diff[i] - 1.0e-10)) / 5000,
                            signP=m.signp[i],
                            pos=m.positive[i],
                        )
                    )
                if ctrl == "main" and tag == "ZL":
                    data.append(
                        b[
                            [
                                "index",
                                "page",
                                "line",
                                "pos",
                                "sheet",
                                "hand",
                                "base",
                                "prefix",
                                "word",
                                "mark",
                                "grp",
                                "L1",
                                "R1",
                            ]
                        ].assign(**scores)
                    )
            for ctrl in [
                "main",
                "exact",
                "longleft",
                "firm",
                "noaiin",
                "core",
                "train",
                "test",
                "A",
                "B",
            ]:
                if tag != "ZL" and ctrl != "main":
                    continue
                v = sample(
                    x[x.L1.str.len() >= 3] if ctrl == "longleft" else x, "L1", ctrl
                )
                if not len(v):
                    continue
                Y = matrices(v)["last"]
                z = Matched(v, Y=Y)
                for j, key in enumerate(plain):
                    if z.null[j] + z.obs[j] > 0:
                        letters.append(
                            dict(
                                tag=tag,
                                prefix=p,
                                ctrl=ctrl,
                                letter=key,
                                n=len(v),
                                plain=z.null[j],
                                marked=z.obs[j],
                                delta=z.diff[j],
                            )
                        )
        print(tag, flush=True)
    a = pd.DataFrame(stats)
    sel = (a.tag == "ZL") & (a.ctrl == "main") & (a.rule == "diff")
    a.loc[sel, "holm4"] = holm(a.loc[sel, "p"].values)
    save("paired", a)
    save("paired_cases", pd.concat(data))
    save("left_letters", letters)


if __name__ == "__main__":
    run()
