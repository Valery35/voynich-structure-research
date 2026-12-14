from common import *

rng = np.random.default_rng(10423)
out = table("lags", "tag control lag metric n observed expected low high p_ge")
for t in ["ZL", "IT"]:
    v, g = data(t)
    b, h, l = info(v)
    X = np.array([r[-1].mean(0) for r in v])
    for ids in g.values():
        X[ids] -= X[ids].mean(0)
    for block in (0, 6):
        num = 2000
        Y = np.tile(np.arange(len(v)), (num, 1))
        strata = co.defaultdict(list)
        for i, (p, r, k, *_) in enumerate(v):
            strata[p, r, (k - 1) // block if block else 0].append(i)
        for ix in strata.values():
            Y[1:, ix] = np.array(ix)[rng.random((num - 1, len(ix))).argsort(1)]
        for gap in ([1, 2, 3, 4, 5, 6, 8, 10] if not block else [1, 2, 3]):
            a, z = np.array(
                [
                    (i, j)
                    for ix in g.values()
                    for i in ix
                    for j in ix
                    if l[j] - l[i] == gap
                ]
            ).T
            for k, key in enumerate(names):
                val = (X[Y[:, a], k] * X[Y[:, z], k]).mean(1)
                if k == 0:
                    allv = val.copy()
                else:
                    allv += val

                def save(key, val):
                    y = val[1:]
                    out(
                        [
                            t,
                            block,
                            gap,
                            key,
                            len(a),
                            val[0],
                            y.mean(),
                            *np.quantile(y, [0.025, 0.975]),
                            (1 + sum(y >= val[0])) / num,
                        ]
                    )

                save(key, val)
            save("mean", allv / 4)
