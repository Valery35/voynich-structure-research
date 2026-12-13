from process import *
import bisect


def onset(w):
    return next(
        (
            x
            for x in ("qo", "ch", "sh", "ot", "ok", "o", "a", "s", "d", "l", "r", "y")
            if w.startswith(x)
        ),
        "*",
    )


classes = ["qo", "ch", "sh", "ot", "ok", "o", "a", "s", "d", "l", "r", "y", "*"]


def evaluate2(d, name, R):
    x = [t["w"] for t in d]
    groups = rowfeatures(d)
    units = sorted(set(t["sheet"] for t in d))
    random.Random(44216).shuffle(units)
    fold = {k: i % 10 for i, k in enumerate(units)}
    rng = random.Random(440123)
    scores = defaultdict(list)
    sim = [[x.copy() for i in range(R)] for k in range(2)]
    for a in range(10):
        f = defaultdict(Counter)
        words = defaultdict(list)
        tally = defaultdict(Counter)
        hold = []
        for i, t in enumerate(d):
            if fold[t["sheet"]] == a:
                hold.append(i)
                continue
            v = groups[i]
            prev = tail(x[i - 1]) if v[2] != "first" else "^"
            z = onset(x[i])
            for k in [(), v[:2], v, (v, prev)]:
                f[k][z] += 1
                if k != (v, prev):
                    words[k, z].append(x[i])
                    tally[k, z][x[i]] += 1
        cache = {}

        def profile(v, prev):
            if (v, prev) in cache:
                return cache[v, prev]
            p = np.array([float(bool(words[(), z])) for z in classes])
            p /= p.sum()
            for k, b in [((), 1), (v[:2], 50), (v, 40), ((v, prev), 40)]:
                if k == (v, prev) and (prev is None or v[2] == "first"):
                    break
                c = np.array([f[k][z] for z in classes])
                p = (c + b * p) / (c.sum() + b)
            cache[v, prev] = (dict(zip(classes, p)), p.cumsum().tolist())
            return cache[v, prev]

        for i in hold:
            t = d[i]
            v = groups[i]
            w = x[i]
            z = onset(w)
            prev = tail(x[i - 1]) if v[2] != "first" else "^"
            pw = 0
            if w in tally[(), z]:
                for k, b in [((), 0), (v[:2], 300), (v, 240)]:
                    pw = (tally[k, z][w] + pw * b) / (len(words[k, z]) + b)
            if pw:
                costs = [-math.log2(profile(v, u)[0][z] * pw) for u in (None, prev)]
                glob = -math.log2(tally[(), z][w] / sum(f[()].values()))
                scores[t["sheet"]].append((glob, *costs))
            for j in range(2):
                for text in sim[j]:
                    y = tail(text[i - 1]) if j and v[2] != "first" else None
                    cdf = profile(v, y)[1]
                    u = classes[bisect.bisect(cdf, rng.random())]
                    for k, b in [(v, 240), (v[:2], 300), ((), 0)]:
                        pool = words[k, u]
                        if rng.random() * (len(pool) + b) < len(pool):
                            text[i] = rng.choice(pool)
                            break
    out = []
    counts = np.array([len(t) for t in scores.values()])
    val = np.array([np.sum(t, axis=0) for t in scores.values()])
    mu = val.sum(0) / counts.sum()
    rng2 = np.random.default_rng(43315)
    s = rng2.multinomial(len(counts), np.full(len(counts), 1 / len(counts)), 5000)
    for j, k in enumerate(["global", "slot", "tail"]):
        dif = val[:, max(0, j - 1)] - val[:, j]
        low, high = np.quantile((s @ dif) / (s @ counts), [0.025, 0.975])
        out.append(
            dict(
                corpus=name,
                model=k,
                n=counts.sum(),
                bits=mu[j],
                gain=dif.sum() / counts.sum(),
                lo=low,
                hi=high,
                better=sum(dif > 0),
                sheets=len(counts),
            )
        )
    if R:
        save(
            "replica",
            [dict(**t, slot=sim[0][0][i], tail=sim[1][0][i]) for i, t in enumerate(d)],
        )
        stats = []
        for k, variants in zip(["original", "slot", "tail"], [[x], *sim]):
            for j, text in enumerate(variants):
                pairs = [
                    (text[i - 1], w, d[i]["sheet"])
                    for i, w in enumerate(text)
                    if groups[i][-1] != "first"
                ]
                q = [w for w, y, _ in pairs if y.startswith("q")]
                idx = defaultdict(set)
                for u, v, h in pairs:
                    idx[u, v].add(h)
                net = sum(
                    int(bool(idx[u, v] - {h})) - int(bool(idx[v, u] - {h}))
                    for u, v, h in pairs
                    if u != v
                )
                stats.append(
                    dict(
                        model=k,
                        trial=j,
                        vocab=len(set(text)),
                        length=sum(map(len, text)) / len(text),
                        adj=net / len(pairs),
                        repeat=sum(u == v for u, v, h in pairs) / len(pairs),
                        dyq=sum(w.endswith("dy") for w in q) / len(q),
                        yq=sum(w.endswith("y") for w in q) / len(q),
                    )
                )
        save("replica_stats", stats)
    return out


if __name__ == "__main__":
    ans = []
    for n in ["ZL", "IT", "caesar", "herbal"]:
        d = read(n) if n in ["ZL", "IT"] else substitute(read(), n)
        ans += evaluate2(d, n, 20 if n == "ZL" else 0)
        save("factor", ans)
