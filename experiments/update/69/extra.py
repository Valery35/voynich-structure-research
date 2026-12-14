from study import *

data = []


def record(src, model, ss):
    d = defaultdict(lambda: [0, 0])
    for p, g, v in events(ss):
        d[p, g][v] += 1
    for k in [2, 5, 10]:
        a = [2 * x * y / ((x + y) * (x + y - 1)) for (x, y) in d.values() if x + y >= k]
        data.append((src, model, k, len(a), np.mean(a)))


for t in ["ZL", "IT"]:
    d = [l.split() for l in open(t + ".txt")]
    ss = manuscript(t)
    record(t, "observed", ss)
    train = [s.replace("o", "B") for s, l in zip(ss, d) if int(l[2]) % 2 == 0]
    val = [s.replace("o", "B") for s, l in zip(ss, d) if int(l[2]) % 2 == 1]
    for y in [0, 1]:
        g = [s for a, s, b in events(ss) if b == y]
        print(
            t,
            y,
            len(g),
            sum("o" in s for s in g),
            sum(len(s) <= 2 for s in g),
            sum(len(s) <= 2 and "o" in s for s in g),
        )
    u = [r for r in contexts(train) if r[0] == 1]
    v = [r for r in contexts(val) if r[0] == 1]
    for f in [lambda r: 0, lambda r: (r[1][0], min(16, len(r[1][1]))), lambda r: r[2]]:
        c = defaultdict(lambda: [0, 0])
        for r in u:
            c[f(r)][r[-1]] += 1
        ok = np.array([int(c[f(r)][1] > c[f(r)][0]) == r[-1] for r in v])
        y = np.array([r[-1] for r in v])
        print(t, len(v), ok.mean(), (ok[y == 1].mean() + ok[y == 0].mean()) / 2)
start = 0
examples = defaultdict(dict)
for i in range(6):
    finish = start
    total = 0
    while total < n:
        total += len(words[finish])
        finish += 1
    if total > n:
        words[finish - 1] = words[finish - 1][: n - total]
    for src, s, w in sources(words[start:finish]):
        for mode in ["merge_i", "odd", "erase"]:
            seq = enc(s, w, mode)
            record(src, mode, seq)
            if mode == "merge_i" and src == "Dante":
                for k, out in enumerate(seq):
                    raw = s[starts[k] : ends[k]]
                    for part, (p, g, y) in zip(raw.split("e")[1:-1], events([out])):
                        assert g.count("B") == part.count("a") + part.count("i")
                        if g.count("B") >= 2:
                            examples[p, g, y][part] = (i, k)
    start = finish
pd.DataFrame(data, columns="source model threshold types equal_weight".split()).to_csv(
    "types.tsv", sep="\t", index=False
)
for key0, d in sorted(examples.items(), key=lambda z: -len(z[1]))[:5]:
    print(key0, list(d.items())[:4])
