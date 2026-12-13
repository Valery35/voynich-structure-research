from automata import *
import multiprocessing as mp

D = {}


def masks(d):
    m = {"all": d["p"] >= 0}
    for t in "AB":
        m[t] = d["L"] == t
        m["H" + t] = m[t] & d["H"]
    for a in "12345":
        m["h" + a] = d["hand"] == a
        if a in "235":
            m["B" + a] = m["B"] & m["h" + a]
    return m


pairsets = [("A", "B"), ("HA", "HB"), ("B2", "B3"), ("B2", "B5"), ("B3", "B5")]


def subsample(d, mask, n, seed):
    idx = np.unique(d["ix"][mask])
    rng = np.random.default_rng(seed)
    rng.shuffle(idx)
    sizes = np.diff(d["off"])[idx]
    m = np.argmin(abs(np.cumsum(sizes) - n)) + 1
    return np.isin(d["ix"], idx[:m])


def job(task):
    v, k, src, tag, seed = task
    if v not in D:
        D[v] = get(v)
    d = D[v]
    ms = masks(d)
    train = (d["fold"] != k) & ms[src]
    if tag:
        u, z = pairsets[int(tag) - 1]
        assert src in (u, z)
        other = (d["fold"] != k) & ms[z if src == u else u]
        target = min(train.sum(), other.sum())
        if not target:
            return None
        if train.sum() > target:
            train = subsample(d, train, target, 1000 * k + 10 * seed + int(tag))
        targets = [u, z]
    elif src == "all":
        targets = list(ms)
    elif src.startswith("h"):
        targets = ["h" + a for a in "12345"]
    elif src in ("A", "B"):
        targets = ["A", "B"]
    elif src.startswith("H"):
        targets = ["HA", "HB"]
    else:
        targets = ["B2", "B3", "B5"]
    test = (d["fold"] == k) & (d["p"] > 0)
    if not train.any() or not any(np.any(ms[t] & test) for t in targets):
        return None
    assert not set(d["s"][train]) & set(d["s"][test])
    idx = np.flatnonzero(test)
    main = src == "all"
    f = fit(d, train, idx, baselines=main)
    b = fit(d, train, idx, "right")
    pred = f["dist"][f["state"][idx]]
    gaps = cutfit(d, train, idx, f, b, main)
    y = d["y"][idx]
    cut = d["cut"][idx]
    bits = -np.log2(pred[np.arange(len(y)), y])
    top = pred.argmax(1)
    if main:
        surprise = np.full(len(train), -1.0)
        surprise[idx] = bits
        peaks = (
            (bits >= 2.5)
            & (bits > np.where(d["p"][idx] > 1, surprise[idx - 1], -1))
            & (bits >= np.where(d["r"][idx] > 0, surprise[(idx + 1) % len(train)], -1))
        )
        gaps["peaks"] = peaks.astype(float)
        a = dict(
            idx=idx,
            pred=top,
            conf=pred.max(1),
            bits=bits,
            logloss=-np.log2(pred.max(1)),
            state=f["codes"][f["state"][idx]],
            depth=f["depth"][f["state"][idx]],
            rank3=(np.argsort(-pred, kind="stable")[:, :3] == y[:, None]).any(1),
            **gaps
        )
        for dep, P in f["baseline"].items():
            a["pred" + str(dep)] = P.argmax(1)
            a["bits" + str(dep)] = -np.log2(P[np.arange(len(y)), y])
        np.savez("cache/" + v + str(k) + ".npz", **a)
        if v == "ZL":
            keys, T, E = compile_model(f, d["K"])
            np.savez(
                "cache/dfa" + str(k) + ".npz",
                P=f["dist"][E],
                T=T,
                E=E,
                codes=f["codes"],
            )
    rows = []
    for t in targets:
        sub = ms[t][idx]
        if not sub.any():
            continue
        for s in np.unique(d["s"][idx[sub]]):
            j = sub & (d["s"][idx] == s)
            h = gapstats(cut[j], gaps["state2"][j] >= 0.5)
            rows.append(
                dict(
                    v=v,
                    fold=k,
                    src=src,
                    target=t,
                    pair=tag,
                    rep=seed,
                    train=int(train.sum()),
                    states=len(f["codes"]) - 1,
                    s=s,
                    n=j.sum(),
                    hits=(top[j] == y[j]).sum(),
                    loss=bits[j].sum(),
                    tp=h["tp"],
                    fp=h["fp"],
                    fn=h["fn"],
                )
            )
    return rows


if __name__ == "__main__":
    Path("cache").mkdir(exist_ok=True)
    jobs = [
        (v, k, "all", 0, 0) for v in ["ZL", "IT", "join", "glyph"] for k in range(10)
    ]
    jobs += [
        ("ZL", k, src, 0, 0)
        for src in [
            "A",
            "B",
            "HA",
            "HB",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "B2",
            "B3",
            "B5",
        ]
        for k in range(10)
    ]
    jobs += [
        ("ZL", k, src, t + 1, seed)
        for t, ab in enumerate(pairsets)
        for k in range(10)
        for src in ab
        for seed in range(1, 4)
    ]
    with mp.Pool(4) as pool:
        R = []
        for j, r in enumerate(pool.imap(job, jobs)):
            if r:
                R += r
            if j in [39, 159] or j % 100 == 99:
                print(j + 1, len(R), flush=True)
                save("tests", R)
    save("tests", R)
