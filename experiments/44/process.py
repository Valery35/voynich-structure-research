from experiment import *
from more import recount


def tail(w):
    if not w:
        return "^"
    return next(
        (
            e
            for e in ["eody", "edy", "dy", "iin", "ey", "ol", "or", "ar"]
            if w.endswith(e)
        ),
        w[-1],
    )


def rowfeatures(d):
    p = []
    for i, t in enumerate(d):
        f = i == 0 or d[i - 1]["line"] != t["line"]
        l = i + 1 == len(d) or d[i + 1]["line"] != t["line"]
        p.append((t["hand"], t["lang"], "first" if f else "last" if l else "body"))
    return p


def rules(feat, w):
    h, l, p = feat
    return [
        (("all",), 0),
        (("hand", h, l), 250),
        (("slot", h, l, p), 150),
        (("edge", h, l, p, tail(w)), 48),
        (("word", h, l, p, w), 30),
    ]


def evaluate(data, name):
    words = [t["w"] for t in data]
    meta = rowfeatures(data)
    sheets = sorted(set(t["sheet"] for t in data))
    random.Random(44216).shuffle(sheets)
    fold = {k: i % 10 for i, k in enumerate(sheets)}
    rng = random.Random(44094)
    names = ["overall", "hand", "position", "ending", "whole"]
    sim = {n: words.copy() for n in names[2:]}
    stats = defaultdict(list)
    hits = Counter()

    def prev(x, i):
        return x[i - 1] if i > 0 and data[i - 1]["line"] == data[i]["line"] else ""

    for a in range(10):
        counts = defaultdict(Counter)
        samples = defaultdict(list)
        for i, t in enumerate(data):
            if fold[t["sheet"]] == a:
                continue
            for key, beta in rules(meta[i], prev(words, i)):
                counts[key][words[i]] += 1
                samples[key].append(words[i])
        for i, t in enumerate(data):
            if fold[t["sheet"]] != a:
                continue
            w = words[i]
            p = 0
            bits = []
            if w in counts["all",]:
                for k, beta in rules(meta[i], prev(words, i)):
                    p = (counts[k][w] + beta * p) / (len(samples[k]) + beta)
                    bits.append(-math.log2(p))
                stats[t["sheet"]].append(bits)
            for level, n in enumerate(names[2:], start=2):
                if name != "ZL":
                    continue
                for k, beta in reversed(rules(meta[i], prev(sim[n], i))[: level + 1]):
                    pool = samples[k]
                    if rng.random() * (len(pool) + beta) < len(pool):
                        sim[n][i] = rng.choice(pool)
                        break
    out = []
    values = np.array([np.sum(v, axis=0) for v in stats.values()])
    lens = np.array([len(v) for v in stats.values()])
    rng2 = np.random.default_rng(43315)
    freq = rng2.multinomial(len(stats), np.full(len(stats), 1 / len(stats)), size=5000)
    totals = values.sum(0) / lens.sum()
    for j, n in enumerate(names):
        prevj = max(0, j - 1)
        change = values[:, prevj] - values[:, j]
        low, high = np.quantile((freq @ change) / (freq @ lens), [0.025, 0.975])
        out.append(
            dict(
                corpus=name,
                model=n,
                total=len(data),
                known=lens.sum(),
                bits=totals[j],
                gain=totals[prevj] - totals[j],
                lo=low,
                hi=high,
                better=sum(change > 0),
                sheets=len(stats),
            )
        )
    if name == "ZL":
        save(
            "free",
            [
                dict(**t, **{n: x[i] for n, x in sim.items()})
                for i, t in enumerate(data)
            ],
        )
        sim["original"] = words
        ri = []
        for n, x in sim.items():
            pairs = [(x[i - 1], w) for i, w in enumerate(x) if prev(x, i)]
            q = [v for v, w in pairs if w.startswith("q")]
            ri.append(
                dict(
                    model=n,
                    vocab=len(set(x)),
                    meanlen=np.mean(list(map(len, x))),
                    adj_order=recount(data, x)[0][0],
                    equal=np.mean([v == w for v, w in pairs]),
                    q=len(q),
                    dyq=np.mean([v.endswith("dy") for v in q]),
                    yq=np.mean([v.endswith("y") for v in q]),
                )
            )
        save("free_stats", ri)
    return out


if __name__ == "__main__":
    ans = []
    for n in ["ZL", "IT", "caesar", "herbal"]:
        d = read(n) if n in ["ZL", "IT"] else substitute(read(), n)
        ans += evaluate(d, n)
        save("process", ans)
