from common import *

rng = np.random.default_rng(10401)
out = table("modes", "tag page hand line n q d ee ii mode excess original")
stats = table("tests", "tag control test n observed expected low high p_ge p_le")
pairs = table(
    "matches", "tag length modes page1 hand1 start1 page2 hand2 start2 commonWords"
)
N = 2000


def check(control, test, n, v):
    r = v[1:]
    stats(
        [
            t,
            control,
            test,
            n,
            v[0],
            r.mean(),
            *np.quantile(r, [0.025, 0.975]),
            (1 + sum(r >= v[0])) / N,
            (1 + sum(r <= v[0])) / N,
        ]
    )


for t in ["ZL", "IT"]:
    v, g = data(t)
    b, h, l = info(v)
    n = np.array([len(r[4]) for r in v])
    start = np.cumsum(n) - n
    X = np.vstack([r[-1] for r in v]).astype("int8")
    totals = np.add.reduceat(X, start, axis=0, dtype=int)
    P = np.zeros_like(totals, float)
    bins = []
    order = np.arange(len(X))
    for ids in g.values():
        P[ids] = (totals[ids].sum(0) + 0.5) / (n[ids].sum() + 1)
        bins.extend(
            [
                start[ids],
                start[ids] + n[ids] - 1,
                np.concatenate(
                    [np.arange(start[j] + 1, start[j] + n[j] - 1) for j in ids]
                ),
            ]
        )
    Z = (totals - n[:, None] * P) / np.sqrt(n[:, None] * P * (1 - P))
    m = Z.argmax(1)
    for i, (p, r, k, c, w, x) in enumerate(v):
        out([t, p, r, k, n[i], *totals[i], names[m[i]], Z[i, m[i]], " ".join(w)])
    # Preserve page/hand and position; contrast all rows with repeated-word-free rows.
    unique = np.array([len(set(x[4])) == len(x[4]) for x in v])
    vals = []
    for rep in range(N):
        if rep:
            for idx in bins:
                order[idx] = rng.permutation(idx)
        M = np.add.reduceat(X[order], start, axis=0, dtype=int)
        vals.append(
            np.r_[
                (M * 2 > n[:, None]).sum(0),
                (((M - n[:, None] * P) ** 2) / (n[:, None] * P * (1 - P))).mean(0),
            ]
        )
    for k, key in enumerate(
        ["majority_" + f for f in names] + ["spread_" + f for f in names]
    ):
        check("words", key, len(n), np.array(vals)[:, k])
    # All eligible contiguous windows. Count unordered pairs across different hands.
    S = np.tile(m, (N, 1)).astype("int32")
    for ids in g.values():
        S[1:, ids] = m[ids][rng.random((N - 1, len(ids))).argsort(1)]
    codes = np.zeros_like(S)
    ok = np.ones(len(m), bool)
    longest = np.zeros(N, int)
    for k in range(1, 16):
        if k > 1:
            j = np.arange(len(m) - k + 1)
            ok[:] = False
            for a in g.values():
                for i, z in zip(a, a[k - 1 :]):
                    if z - i == k - 1 and l[z] - l[i] == k - 1:
                        ok[i] = True
        ix = np.flatnonzero(ok)
        codes[:, ix] = codes[:, ix] * 4 + S[:, ix + k - 1]
        if k < 4:
            continue
        C = codes[:, ix]
        H = h[ix]
        counts = np.zeros(N, int)
        for rep, row in enumerate(C):
            if k <= 6:
                cnt = np.bincount(row * 5 + H - 1, minlength=5 * 4**k).reshape(-1, 5)
                counts[rep] = ((cnt.sum(1) ** 2).sum() - (cnt**2).sum()) // 2
            else:
                # A code shared across hands has distinct min and max hand
                o = np.argsort(row)
                a = row[o]
                d = H[o]
                counts[rep] = np.any((a[1:] == a[:-1]) & (d[1:] != d[:-1]))
        longest[counts > 0] = k
        if k <= 6:
            check("labels", "pairs" + str(k), len(ix), counts)
        if counts[0] and k >= 6:
            seen = co.defaultdict(list)
            for i, x in zip(ix, C[0]):
                for j in seen[x]:
                    if h[i] == h[j]:
                        continue

                    def words(z):
                        return set(w for r in v[z : z + k] for w in r[4])

                    pairs(
                        [
                            t,
                            k,
                            " ".join(names[q] for q in m[i : i + k]),
                            v[j][0],
                            h[j],
                            l[j],
                            v[i][0],
                            h[i],
                            l[i],
                            len(words(i) & words(j)),
                        ]
                    )
                seen[x].append(i)
        if not counts.any():
            break
    assert k < 15 or not counts.any()
    check("labels", "longest", len(v), longest)
