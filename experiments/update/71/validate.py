from experiment import *

for rule in ["odd", "mod3", "long"]:
    for u in ["raw", "known"]:
        k = 3 if rule == "mod3" else 2
        x = np.array([-1, 1, 0, -1, -1, k - 1, -1, 0])
        tab = weights(rule, u)
        q, p = infer(x, rule, u)
        exact = np.zeros(len(x))
        total = 0
        for flags in itertools.product([0, 1], repeat=len(x) - 1):
            b = np.r_[flags, 1]
            prev = 0
            z = 1.0
            for j in np.flatnonzero(b) + 1:
                seg = x[prev:j]
                v = seg[seg >= 0]
                z *= sum(
                    tab[j - prev, len(v), c]
                    * np.prod(np.where(v == c, 0.98, 0.02 / (k - 1)))
                    for c in range(k)
                )
                prev = j
            exact += b * z
            total += z
        assert np.allclose(q, exact / total)
        for i, t in enumerate(np.flatnonzero(x >= 0)):
            y = x.copy()
            y[t] = (y[t] + 1) % k
            assert np.allclose(infer(y, rule, u)[1][i], p[i])
print("All small partitions and leave-one-out checks passed.")
