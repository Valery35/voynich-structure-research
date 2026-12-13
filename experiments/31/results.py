from experiment import *


def oof(v):
    blocks = []
    for k in range(10):
        with np.load("cache/" + v + str(k) + ".npz") as u:
            blocks.append(pd.DataFrame({a: u[a] for a in u.files}))
    return pd.concat(blocks).sort_values("idx").reset_index(drop=True)


def scores(v):
    d = get(v)
    t = oof(v)
    ix = t.idx.to_numpy()
    assert np.array_equal(ix, np.flatnonzero(d["p"]))
    y = d["y"][ix]
    cut = d["cut"][ix]
    out = []
    gap = []
    a = d["off"]
    size = np.diff(a)
    sets = {
        "all": np.ones(len(ix), bool),
        "A": d["L"][ix] == "A",
        "B": d["L"][ix] == "B",
        "deep": d["p"][ix] >= 7,
        "definite": ~d["weak"][ix],
    }
    for h in "12345":
        sets["h" + h] = d["hand"][ix] == h
    for s, m in sets.items():
        for k in ["0", "1", "2", "3", "5", "7", ""]:
            out.append(
                dict(
                    ver=v,
                    subset=s,
                    model=k or "auto",
                    n=sum(m),
                    hits=sum(t["pred" + k].values[m] == y[m]),
                    acc=(t["pred" + k].values[m] == y[m]).mean(),
                    bits=t["bits" + k].values[m].mean(),
                    top3=t.rank3.values[m].mean() if not k else "",
                )
            )
        for k in ["peaks", "pair", "state1", "edge", "state2", "symmetric3"]:
            u = t[k].values >= 0.5
            relevant = np.bincount(d["ix"][ix[m]], minlength=len(size)) > 0
            fail = np.bincount(d["ix"][ix[m & (u != cut)]], minlength=len(size)) > 0
            eligible = relevant & (size >= 20)
            gap.append(
                dict(
                    ver=v,
                    subset=s,
                    model=k,
                    n=m.sum(),
                    **gapstats(cut[m], u[m]),
                    long_n=sum(eligible),
                    exact=sum(eligible & ~fail),
                    rate=np.mean(~fail[eligible])
                )
            )
    if v == "ZL":
        t["frag"] = d["ix"][ix]
        t["pos"] = d["p"][ix]
        t["truth"] = [units[x] for x in y]
        t["expected"] = [units[x] for x in t.pred]
        t["cut"] = cut.astype(int)
        t["weak"] = d["weak"][ix].astype(int)
        t["context"] = ["".join(decode(int(c))) for c in t.state]
        save(
            "predictions",
            t[
                [
                    "frag",
                    "pos",
                    "context",
                    "truth",
                    "expected",
                    "conf",
                    "bits",
                    "depth",
                    "rank3",
                    "cut",
                    "weak",
                    "peaks",
                    "pair",
                    "state1",
                    "edge",
                    "state2",
                    "symmetric3",
                ]
            ],
        )
        S = []
        for name, z in [
            ("order1", t.bits1 - t.bits),
            ("order3", t.bits3 - t.bits),
            ("order7", t.bits7 - t.bits),
        ]:
            S.append(dict(name=name, **bootstrap(d["s"][ix], z.values)))
        save("memory", S)
    return out, gap


def bootstrap(s, y):
    w, j = np.unique(s, return_inverse=True)
    scores = np.bincount(j, weights=y)
    n = np.bincount(j)
    draw = np.random.default_rng(311).integers(len(w), size=(10000, len(w)))
    delta = scores[draw].sum(1) / n[draw].sum(1)
    return dict(
        sheets=len(w),
        gain=np.mean(y),
        pos=sum(scores > 0),
        lo=np.quantile(delta, 0.025),
        hi=np.quantile(delta, 0.975),
    )


def pool(t):
    n = t.n.sum()
    h = t.hits.sum()
    tp = t.tp.sum()
    fp = t.fp.sum()
    fn = t.fn.sum()
    return dict(
        n=n // t.rep.nunique(),
        sheets=t.s.nunique(),
        train_mean=t.groupby(["fold", "rep"]).train.first().mean(),
        states=t.groupby(["fold", "rep"]).states.first().mean(),
        acc=h / n,
        bits=t.loss.sum() / n,
        precision=tp / (tp + fp),
        recall=tp / (tp + fn),
        f1=2 * tp / (2 * tp + fp + fn),
    )


def transfer():
    d = read("tests")
    rows = []
    for (v, p, src, tgt), t in d.groupby(["v", "pair", "src", "target"]):
        rows.append(dict(ver=v, pair=p, src=src, target=tgt, **pool(t)))
    save("transfer", rows)
    contrasts = []
    for p, (u, v) in enumerate(pairsets, 1):
        for src, tgt in [(u, v), (v, u)]:
            t = d.query("pair==@p and target==@tgt")
            a, b = [
                t[t.src == q]
                .groupby("s")[["n", "loss", "hits", "tp", "fp", "fn"]]
                .mean()
                .to_numpy()
                for q in [src, tgt]
            ]
            assert np.array_equal(a[:, 0], b[:, 0])
            draw = np.random.default_rng(313).integers(len(a), size=(10000, len(a)))
            draw[0] = np.arange(len(a))

            def met(a):
                n, loss, hits, tp, fp, fn = a[draw].sum(1).T
                return np.array([-loss / n, hits / n, 2 * tp / (2 * tp + fp + fn)])

            for k, x in zip(["bits_saved", "acc", "f1"], met(b) - met(a)):
                contrasts.append(
                    dict(
                        src=src,
                        target=tgt,
                        measure=k,
                        n=a[:, 0].sum(),
                        sheets=len(a),
                        advantage_own=x[0],
                        lo=np.quantile(x, 0.025),
                        hi=np.quantile(x, 0.975),
                    )
                )
    save("differences", contrasts)


if __name__ == "__main__":
    O = []
    G = []
    for v in V + ["glyph"]:
        o, g = scores(v)
        O += o
        G += g
    save("scores", O)
    save("spacing", G)
    transfer()
