import re, itertools, numpy as np, pandas as pd
from collections import Counter


def gaps(ss, split):
    for w, g in zip(ss, split):
        m = list(re.finditer("edy|ey", w))
        for a, b in zip(m, m[1:]):
            yield g, w[a.end() : b.start()], int(a.group() != b.group())


def check(ss, split):
    part, strings, y = zip(*gaps(ss, split))
    test = np.array(part) == 1
    train = ~test
    y = np.array(y)
    chars = sorted(set("".join(np.array(strings)[train])))
    X = np.array([[w.count(c) % 2 for w in strings] for c in chars])
    out = []
    for k in [1, 2]:
        for ids in itertools.combinations(range(len(chars)), k):
            pred = np.bitwise_xor.reduce(X[list(ids)], axis=0)
            hit = pred == y

            def ba(mask):
                return (hit[mask & (y == 0)].mean() + hit[mask & (y == 1)].mean()) / 2

            out.append(
                [
                    k,
                    "".join(chars[j] for j in ids),
                    hit[train].mean(),
                    ba(train),
                    hit[test].mean(),
                    ba(test),
                    test.sum(),
                    (1 - y[test]).mean(),
                ]
            )
    return pd.DataFrame(
        out, columns="size sign trainAcc trainBA testAcc testBA n noSwitch".split()
    )


if __name__ == "__main__":
    for t in ["ZL", "IT"]:
        w = [l.split() for l in open(t + ".txt")]
        ss = ["".join(l[3:]) for l in w]
        split = [int(l[2]) % 2 for l in w]
        tab = check(ss, split)
        tab.to_csv(t + "_parity.tsv", sep="\t", index=False)
        for k, g in tab.groupby("size"):
            print(t, g.nlargest(1, "trainBA").to_string(index=False))
        for part in [0, 1]:
            d = Counter(
                (tuple(sorted(c for c, n in Counter(s).items() if n % 2)), v)
                for p, s, v in gaps(ss, split)
                if p == part
            )
            print(
                part,
                sum(min(d[k, 0], d[k, 1]) for k in set(x[0] for x in d)),
                sum(d.values()),
                d[(), 0],
                d[(), 1],
            )
