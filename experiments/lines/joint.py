from common import *

rng = np.random.default_rng(10442)
out = table("joint", "length pairs expected low high p_ge")
d = co.defaultdict(dict)
for r in rows("modes"):
    d[r["page"], r["hand"], int(r["line"])][r["tag"]] = r["mode"]
idx = {k: i for i, k in enumerate(d) if len(d[k]) == 2}
idx = {k: i for i, k in enumerate(idx)}
y = np.array([names.index(d[k]["ZL"]) if d[k]["ZL"] == d[k]["IT"] else -1 for k in idx])
grp = co.defaultdict(list)
for (p, h, l), i in idx.items():
    grp[p, h].append(i)
a = np.tile(y, (2000, 1))
for g in grp.values():
    a[1:, g] = y[g][rng.random((1999, len(g))).argsort(1)]
for K in [6, 7, 8]:
    windows = []
    hand = []
    for p, h, l in idx:
        ids = [idx.get((p, h, l + i)) for i in range(K)]
        if None not in ids:
            windows.append(ids)
            hand.append(int(h))
    hands = np.array(hand)
    v = []
    for x in a:
        w = x[windows]
        mask = w.min(1) >= 0
        z = w[mask] @ (4 ** np.arange(K))

        def pairs(c):
            n = np.unique(c, return_counts=True)[1]
            return (n * (n - 1)).sum() // 2

        v.append(pairs(z) - pairs(z * 6 + hands[mask]))
    null = np.array(v[1:])
    out(
        [
            K,
            v[0],
            null.mean(),
            *np.quantile(null, [0.025, 0.975]),
            (1 + sum(null >= v[0])) / 2000,
        ]
    )
