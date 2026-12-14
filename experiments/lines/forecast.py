from common import *

rng = np.random.default_rng(104)
out = table("forecast", "tag test group metric n mse0 mse1 gain_percent delta lo hi")
save = table(
    "line_predictions",
    "tag test page hand line targetLine n aiin daiin "
    + " ".join(s + f for s in ("actual_", "base_", "plus_") for f in names),
)
coef = table("weights", "tag test source target mean min max")
for t in ["ZL", "IT"]:
    v, g = data(t)
    b, h, l = info(v)
    n = np.array([len(r[4]) for r in v])
    prev = np.zeros((len(v), 5))
    for a in g.values():
        k = 0
        counts = np.zeros(4)
        for i in a:
            prev[i] = [
                *((counts + 10 * np.array([0.15, 0.35, 0.15, 0.1])) / (k + 10)),
                np.log1p(k),
            ]
            counts += v[i][-1].sum(0)
            k += n[i]
    base = np.column_stack(
        [
            h[:, None] == np.arange(1, 6),
            [r[3] == "A" for r in v],
            [r[3] == "B" for r in v],
            l == 1,
            np.log(l + 1),
            n,
            n % 2,
            prev,
        ]
    )
    total = np.array([r[-1].mean(0) for r in v])
    markers = np.array([[int(w in r[4]) for w in ["aiin", "daiin"]] for r in v])
    u, z = np.array(
        [(i, j) for a in g.values() for i, j in zip(a, a[1:]) if l[j] == l[i] + 1]
    ).T

    def check(test, i, j, X, A, Y, labels):
        pr = np.zeros_like(Y)
        plus = pr.copy()
        weights = []
        folds = np.unique(b[i])
        for f in folds:
            mask = b[i] == f
            train = ~mask
            for raw, store in [(X, pr), (np.column_stack([X, A]), plus)]:
                mu = raw[train].mean(0)
                sd = raw[train].std(0)
                sd[sd < 1e-8] = 1
                R = (raw - mu) / sd
                T = R[train]
                center = Y[train].mean(0)
                W = np.linalg.solve(
                    T.T @ T + 20 * np.eye(T.shape[1]), T.T @ (Y[train] - center)
                )
                store[mask] = np.clip(center + R[mask] @ W, 0, 1)
            weights.append((W / sd[:, None])[-len(labels) :])
        for a, label in enumerate(labels):
            for k, m in enumerate(names):
                val = np.array(weights)[:, a, k]
                coef([t, test, label, m, val.mean(), val.min(), val.max()])
        for k, idx in enumerate(i):
            save(
                [
                    t,
                    test,
                    v[idx][0],
                    h[idx],
                    l[idx],
                    l[j[k]],
                    n[idx],
                    *markers[idx],
                    *Y[k],
                    *pr[k],
                    *plus[k],
                ]
            )
        for group, mask in (
            [("all", np.ones(len(i), bool))]
            + [(str(d), h[i] == d) for d in range(1, 6)]
            + (
                [("aiin", markers[i, 0] > 0), ("daiin", markers[i, 1] > 0)]
                if test == "markers"
                else []
            )
        ):
            if not mask.sum():
                continue
            e0 = (Y[mask] - pr[mask]) ** 2
            e1 = (Y[mask] - plus[mask]) ** 2
            keys, ind = np.unique(b[i[mask]], return_inverse=True)
            s = np.array([(e0 - e1)[ind == k].sum(0) for k in range(len(keys))])
            boot = rng.multinomial(len(keys), np.ones(len(keys)) / len(keys), 4999)
            diff = (boot @ s) / (boot @ np.bincount(ind))[:, None]
            for k, m in enumerate(names + ["mean"]):
                a = e0[:, k].mean() if k < 4 else e0.mean()
                d = e1[:, k].mean() if k < 4 else e1.mean()
                out(
                    [
                        t,
                        test,
                        group,
                        m,
                        len(e0),
                        a,
                        d,
                        100 * (a - d) / a if a else 0,
                        a - d,
                        *np.quantile(
                            diff[:, k] if k < 4 else diff.mean(1), [0.025, 0.975]
                        ),
                    ]
                )

    for gap in (0, 1):
        i = np.arange(len(v))
        A = np.array([r[-1][: len(r[4]) // 2 - gap].mean(0) for r in v])
        Y = np.array([r[-1][len(r[4]) // 2 + gap :].mean(0) for r in v])
        check("half" if not gap else "gap", i, i, base, A, Y, names)
    check(
        "markers",
        u,
        z,
        np.column_stack([base[u], total[u]]),
        markers[u],
        total[z],
        ["aiin", "daiin"],
    )
    check("next", u, z, base[u], total[u], total[z], names)
    # Sensitivity checks after main analysis
    i = np.arange(len(v))
    other = np.zeros_like(total)
    for a in g.values():
        counts = (total[a] * n[a, None]).sum(0)
        other[a] = (
            counts - total[a] * n[a, None] + 10 * np.array([0.15, 0.35, 0.15, 0.1])
        ) / (n[a].sum() - n[a, None] + 10)
    L = np.array([r[-1][: len(r[4]) // 2].mean(0) for r in v])
    R = np.array([r[-1][len(r[4]) // 2 :].mean(0) for r in v])
    check("otherPageLines", i, i, np.column_stack([base, other]), L, R, names)
    uniq = np.array(
        [
            not set(w[: len(w) // 2]).intersection(w[len(w) // 2 :])
            for p, hand, num, c, w, x in v
        ]
    )
    ii = i[uniq]
    check("noExactOverlap", ii, ii, base[ii], L[ii], R[ii], names)
    check(
        "nextOthers",
        u,
        z,
        np.column_stack([base[u], other[z]]),
        total[u],
        total[z],
        names,
    )
    # Exclude both the source and target from the page control
    pairmean = np.zeros_like(total)
    for a in g.values():
        for idx, y0 in zip(a, a[1:]):
            take = [j for j in a if j not in (idx, y0)]
            pairmean[idx] = (
                (total[take] * n[take, None]).sum(0)
                + 10 * np.array([0.15, 0.35, 0.15, 0.1])
            ) / (n[take].sum() + 10)
    check(
        "nextExcludePair",
        u,
        z,
        np.column_stack([base[u], pairmean[u]]),
        total[u],
        total[z],
        names,
    )
    A = np.column_stack(
        [markers[u], total[u] * markers[u, 0, None], total[u] * markers[u, 1, None]]
    )
    check(
        "interact",
        u,
        z,
        np.column_stack([base[u], total[u]]),
        A,
        total[z],
        ["aiin", "daiin"] + [m + "_" + q for m in ["aiin", "daiin"] for q in names],
    )
