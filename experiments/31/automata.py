from corpus import *
from scipy.special import rel_entr


def fit(d, train, idx, side="left", baselines=False):
    # Inputs are symbol strings only. Index zero is the default context.
    K = d["K"]
    y = d["y"] if side == "left" else np.roll(d["y"], 1)
    valid = train & (d["p"] > 0)
    table = d[side]
    base = np.bincount(y[valid], minlength=K) + 0.5
    base /= base.sum()
    st = np.zeros(len(y), np.int32)
    dist = [base[None]]
    codes = [0]
    amount = [int(valid.sum())]
    depth = [0]
    prev = base[None]
    prevkeys = np.array([0], np.int64)
    prev_raw = prev
    baseline = {}
    if baselines:
        baseline[0] = np.tile(base, (len(idx), 1))
    for dep, (keys, ids) in enumerate(table, 1):
        sel = valid & (keys[ids] != 0)
        counts = np.bincount(ids[sel] * K + y[sel], minlength=len(keys) * K).reshape(
            -1, K
        )
        n = counts.sum(1)
        nonzero = np.flatnonzero(n)
        raw = counts[nonzero]
        N = n[nonzero, None]
        kk = keys[nonzero]
        par = np.searchsorted(prevkeys, kk % (33 ** (dep - 1)))
        assert np.all(prevkeys[par] == kk % (33 ** (dep - 1)))
        alpha = 4 + 2 * dep
        pr = (raw + alpha * prev[par]) / (N + alpha)
        if dep == 1:
            keep = np.ones(len(kk), bool)
        else:
            keep = N[:, 0] >= 20
            w0 = np.flatnonzero(keep)
            gain = (
                np.sum(rel_entr(raw[w0] / N[w0], prev_raw[par[w0]]), axis=1)
                * N[w0, 0]
                / np.log(2)
            )
            keep[w0] = gain >= 16
        if baselines:
            b = baseline[dep - 1].copy()
            lookup = np.full(len(keys), -1, np.int32)
            lookup[nonzero] = np.arange(len(nonzero))
            j = lookup[ids[idx]]
            hit = j >= 0
            b[hit] = pr[j[hit]]
            baseline[dep] = b
            if dep - 1 in (4, 6):
                del baseline[dep - 1]
        lookup = np.zeros(len(keys), np.int32)
        lookup[nonzero[keep]] = np.arange(sum(keep)) + len(codes)
        z = lookup[ids]
        st = np.where(z > 0, z, st)
        dist.append(pr[keep])
        codes.extend(kk[keep])
        amount.extend(N[keep, 0])
        depth.extend([dep] * sum(keep))
        prev = pr
        prev_raw = raw / N
        prevkeys = kk
    return dict(
        state=st,
        dist=np.vstack(dist),
        codes=np.array(codes),
        amount=np.array(amount),
        depth=np.array(depth),
        baseline=baseline,
    )


def cutfit(d, train, idx, f, b, full=True):
    y = d["y"]
    n = len(y)
    tr = train & (d["p"] > 0)
    L = f["state"]
    R = b["state"]
    label = d["cut"]
    rate = label[tr].mean()

    def prob(key, strength, prior, cap=0):
        if not cap:
            _, key = np.unique(key, return_inverse=True)
            cap = len(_)
        den = np.bincount(key[tr], minlength=cap)
        num = np.bincount(key[tr & label], minlength=cap)
        return (num[key[idx]] + strength * prior) / (den[key[idx]] + strength)

    def joint(a, b):
        return a.astype(np.int64) * (b.max() + 1) + b

    out = {}
    one = prob(np.roll(y, 1), 20, rate, d["K"])
    pair = prob(np.roll(y, 1) * d["K"] + y, 20, rate, d["K"] ** 2)
    edge = prob(L * d["K"] + y, 12, pair, len(f["codes"]) * d["K"])
    other = prob(R * d["K"] + np.roll(y, 1), 12, pair, len(b["codes"]) * d["K"])
    out["state2"] = prob(joint(L, R), 12, 0.5 * (edge + other))
    out["edge"] = edge
    if full:
        out["state1"] = prob(L, 12, one, len(f["codes"]))
        out["pair"] = pair
        a = pair
        for k in (1, 2):
            l = d["left"][k][1]
            r = d["right"][k][1]
            a = prob(joint(l, r), 20, a)
        out["symmetric3"] = a
    return out


def gapstats(y, z):
    tp = int((y & z).sum())
    fp = int((~y & z).sum())
    fn = int((y & ~z).sum())
    return dict(
        tp=tp,
        fp=fp,
        fn=fn,
        precision=tp / max(1, tp + fp),
        recall=tp / max(1, tp + fn),
        f1=2 * tp / max(1, 2 * tp + fp + fn),
        accuracy=1 - (fp + fn) / len(z),
    )


def charstats(y, probs):
    return dict(
        acc=(probs.argmax(1) == y).mean(),
        bits=-np.log2(probs[np.arange(len(y)), y]).mean(),
    )


def compile_model(model, K):
    codes = model["codes"]
    raw = {int(c): i for i, c in enumerate(codes)}
    # Include prefixes to make all transitions deterministic.
    labels = [tuple(units.index(k) for k in decode(int(c))) for c in codes]
    full = set(labels)
    for l in labels:
        full.update(l[:j] for j in range(len(l)))
    keys = sorted(full, key=lambda x: (len(x), x))
    nodes = {l: i for i, l in enumerate(keys)}
    out = {l: i for i, l in enumerate(labels)}

    def suf(l, D):
        while l not in D:
            l = l[1:]
        return D[l]

    trans = np.array([[suf(l + (c,), nodes) for c in range(K)] for l in keys])
    emit = np.array([suf(l, out) for l in keys])
    return keys, trans, emit


if __name__ == "__main__":
    import time

    d = get("ZL")
    tr = d["fold"] != 0
    idx = np.flatnonzero(~tr & (d["p"] > 0))
    t = time.time()
    a = fit(d, tr, idx, baselines=True)
    b = fit(d, tr, idx, "right")
    print("fit", time.time() - t, len(a["codes"]), len(b["codes"]))
    u = cutfit(d, tr, idx, a, b)
    print("done", time.time() - t)
    print(charstats(d["y"][idx], a["dist"][a["state"][idx]]))
    for k, q in u.items():
        print(k, gapstats(d["cut"][idx], q >= 0.5))
