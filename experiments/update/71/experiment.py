from common import *
import math, ctypes, functools

lib = ctypes.CDLL("./dp.so")
ptr = ctypes.c_void_p
lib.solve.argtypes = [ctypes.c_int, ptr, ctypes.c_int, ptr, ptr, ptr]
lib.solve.restype = None
forms = ["ey", "edy", "eody"]


def category(L, rule):
    return L % 2 if rule == "odd" else L % 3 if rule == "mod3" else int(L >= 5)


@functools.lru_cache(None)
def weights(rule, unit):
    tab = np.zeros((41, 21, 3))
    for L in range(1, 21):
        for m in range(L + 1):
            for j in range((L - m if unit == "raw" else 0) + 1):
                tab[L + j, m, category(L, rule)] += (
                    0.25
                    * 0.75 ** (L - 1)
                    * (math.comb(L - m, j) * 0.5 ** (L - m) if unit == "raw" else 1)
                )
    return tab


def infer(obs, rule, unit):
    K = 3 if rule == "mod3" else 2
    x = np.array(obs, dtype=np.int32)
    q = np.zeros(len(x))
    p = np.zeros((len(x), 3))
    t = weights(rule, unit)
    lib.solve(len(x), x.ctypes.data, K, t.ctypes.data, q.ctypes.data, p.ctypes.data)
    assert np.isfinite(q).all() and abs(q[-1] - 1) < 1e-6
    idx = x >= 0
    z = p[idx, :K]
    if len(z):
        z /= z.sum(1, keepdims=True)
        z = z * (0.98 - 0.02 / (K - 1)) + 0.02 / (K - 1)
    return q, z


def evaluate(samples, rule, unit, control, seed, ms=False):
    r = np.random.default_rng(seed)
    scores = []
    truth = []
    ys = []
    pred = []
    ids = []
    pos = []
    for i, (obs, bounds, group) in enumerate(samples):
        x = np.array(obs, dtype=int)
        idx = x >= 0
        if control == "mask":
            x[idx] = -2
        if control == "shuffle":
            x[idx] = r.permutation(x[idx])
        q, p = infer(x, rule, unit)
        mask = np.zeros(len(x), bool)
        mask[12:-12] = True
        if not mask.any():
            continue
        if control != "mask":
            ys.extend(x[idx & mask])
            pred.extend(p[mask[idx]])
        scores.extend(q[mask])
        truth.extend(bounds[mask])
        ids.extend([i] * mask.sum())
        pos.extend(np.flatnonzero(mask))
    scores = np.array(scores)
    truth = np.array(truth, bool)
    ids = np.array(ids)
    pos = np.array(pos)
    take = len(scores) // (6 if unit == "raw" else 4)
    rank = np.lexsort((r.random(len(scores)), -scores))
    b = np.zeros(len(scores), bool)
    b[rank[:take]] = True
    tp = (truth & b).sum()

    def spans(a):
        ix = np.flatnonzero(a)
        return set(
            zip(
                ix[:-1][ids[ix[:-1]] == ids[ix[1:]]],
                ix[1:][ids[ix[:-1]] == ids[ix[1:]]],
            )
        )

    T = spans(truth)
    P = spans(b)
    data = dict(
        N=len(b),
        true=truth.sum(),
        calls=take,
        tp=tp,
        precision=tp / take,
        recall=tp / truth.sum(),
        rate=truth.mean(),
        words=len(T & P) / len(T),
        top=truth[rank[: len(b) // 100]].mean(),
        brier=np.mean((truth - scores) ** 2),
    )
    if len(ys):
        y = np.array(ys)
        pr = np.array(pred)
        base = np.bincount(y, minlength=pr.shape[1]) / len(y)
        data.update(
            markers=len(y),
            baseline=-np.log2(base[y]).mean(),
            loss=-np.log2(pr[np.arange(len(y)), y]).mean(),
        )
        data["gain"] = data["baseline"] - data["loss"]
    if ms and control == "full":
        pd.DataFrame(
            dict(
                span=ids,
                after_unit=pos + 1,
                visible=truth.astype(int),
                prob=scores,
                selected=b.astype(int),
            )
        ).to_csv(ms + "_" + rule + ".tsv", sep="\t", index=False, float_format="%.6g")
    return data


def synth(s, w, rule, unit):
    sizes = np.array(list(map(len, w)))
    marks = np.repeat([category(l, rule) for l in sizes], sizes)
    lens = np.array([len(key[c]) if unit == "raw" and c != "e" else 1 for c in s])
    idx = lens.cumsum() - 1
    obs = np.full(idx[-1] + 1, -1)
    sel = np.frombuffer(s.encode(), np.uint8) == 101
    obs[idx[sel]] = marks[sel]
    b = np.zeros(len(obs), bool)
    b[idx[sizes.cumsum() - 1]] = True
    return [(obs[i : i + 500], b[i : i + 500], 0) for i in range(0, len(obs), 500)]


def manuscript_data(t, rule):
    out = []
    K = 3 if rule == "mod3" else 2
    for l in open(t + ".txt"):
        page, g, sh, *w = l.split()
        s = "".join(w)
        tokens = re.findall("|".join(forms[:K]) + r"|.", s)
        y = np.array([forms.index(v) if v in forms[:K] else -1 for v in tokens])
        b = np.isin(np.cumsum(list(map(len, tokens))), np.cumsum(list(map(len, w))))
        out.append((y, b, page))
    return out


def run():
    rows = []
    for t in ["ZL", "IT"]:
        for rule in ["odd", "mod3", "long"]:
            ms = manuscript_data(t, rule)
            for c in ["full", "mask", "shuffle"]:
                rows.append(
                    dict(
                        source=t,
                        rule=rule,
                        unit="raw",
                        control=c,
                        block=-1,
                        **evaluate(ms, rule, "raw", c, 710, t)
                    )
                )
    start = 0
    for i in range(6):
        finish = start
        total = 0
        while total < n:
            total += len(words[finish])
            finish += 1
        if total > n:
            words[finish - 1] = words[finish - 1][: n - total]
        for src, s, w in sources(words[start:finish]):
            for rule in ["odd", "mod3", "long"]:
                for unit in ["raw", "known"]:
                    samples = synth(s, w, rule, unit)
                    for c in ["full", "mask", "shuffle"]:
                        rows.append(
                            dict(
                                source=src,
                                rule=rule,
                                unit=unit,
                                control=c,
                                block=i,
                                **evaluate(samples, rule, unit, c, 710 + i)
                            )
                        )
        start = finish
        print(i, flush=True)
        df = pd.DataFrame(rows)
        df.to_csv("results.tsv", index=False, sep="\t")
        df.drop(columns="block").groupby(
            ["source", "rule", "unit", "control"]
        ).mean().to_csv("means.tsv", sep="\t")


if __name__ == "__main__":
    run()
