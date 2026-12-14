from base import *


def events(seq):
    for s in seq:
        m = list(re.finditer("edy|ey", s))
        for a, b in zip(m, m[1:]):
            yield a.group(), s[a.end() : b.start()], int(a.group() != b.group())


def describe(seq):
    p = measure(seq)
    d = defaultdict(lambda: [0, 0])
    for a, s, v in events(seq):
        d[a, s][v] += 1
    p["trans"] = sum(map(sum, d.values()))
    p["floor"] = sum(min(v) for v in d.values()) / p["trans"]
    p["discord"] = sum(x * y for x, y in d.values()) / sum(
        (x + y) * (x + y - 1) / 2 for x, y in d.values()
    )
    return p


def sources(w):
    s = "".join(w)
    yield "Dante", s, w
    yield "letters", "".join(rnd.sample(s, len(s))), w
    q = rnd.sample(w, len(w))
    yield "words", "".join(q), q
    yield "pairs", euler(s), w


def enc(s, w, mode):
    x = np.frombuffer(s.encode(), np.uint8)
    mark = x == 97
    out = lut[x].astype("U3")
    if mode == "erase":
        out[mark] = ""
    if mode.startswith("merge"):
        out[x == ord(mode[-1])] = "B"
    if mode in ["odd", "first", "last"]:
        ln = np.array(list(map(len, w)))
        j = ln.cumsum() - 1
        mark = np.zeros(n, bool)
        mark[j] = (
            ln % 2
            if mode == "odd"
            else np.isin(x[j - ln + 1 if mode == "first" else j], list(b"aeiou"))
        )
    before = np.r_[0, mark.cumsum()[:-1]]
    out[(x == 101) & ((before - before[starts][seg]) % 2 == 1)] = "edy"
    return ["".join(v.tolist()) for v in np.split(out, starts[1:])]


def cover(t, h):
    lines = [l.split() for l in open(t + ".txt") if h == "all" or l.split()[1][2] == h]
    S = ["".join(l[3:]) for l in lines]
    gaps = [s for a, s, v in events(S) if v]
    C = Counter(c for s in gaps for c in set(s))
    for c in sorted(C):
        coverage.append([t, h, c, C[c], len(gaps), C[c] / len(gaps)])
    for k in [1, 2]:
        # exact best observed union
        masks = {c: np.array([c in s for s in gaps]) for c in C}
        hit, chars = max(
            (np.logical_or.reduce([masks[c] for c in cs]).sum(), "".join(cs))
            for cs in itertools.combinations(sorted(C), k)
        )
        best.append([t, h, k, chars, hit, len(gaps), len(gaps) - hit])


def contexts(seq):
    for prev, g, y in events(seq):
        if "B" not in g:
            continue
        # only visible gap and previous form. nearest neighbours for each B
        pad = "^^" + g + "$$"
        for j in [i + 2 for i, c in enumerate(g) if c == "B"]:
            assert pad[j] == "B"
        near = tuple(
            (pad[j - 2 : j], pad[j + 1 : j + 3])
            for j in range(2, len(g) + 2)
            if pad[j] == "B"
        )
        yield g.count("B"), (prev, g), near, y


def test(src, mode, train, test):
    a = list(contexts(train))
    b = list(contexts(test))
    for subset in ["one", "multi", "any"]:
        filt = lambda r: subset == "any" or (r[0] == 1) == (subset == "one")
        u = list(filter(filt, a))
        v = list(filter(filt, b))
        for kind in ["count", "exact", "near"]:

            def features(r):
                n, (prev, g), near, y = r
                if kind == "exact":
                    return [(prev, g), g, n]
                if kind == "near":
                    return [near, tuple((l[-1], r[0]) for l, r in near), n]
                return [n]

            counts = defaultdict(lambda: [0, 0])
            for r in u:
                for j, key0 in enumerate(features(r)):
                    counts[j, key0][r[-1]] += 1
            preds = []
            for r in v:
                for j, key0 in enumerate(features(r)):
                    c = counts[j, key0]
                    if sum(c) >= 5:
                        break
                preds.append(int(c[1] > c[0]))
            y = np.array([r[-1] for r in v])
            ok = np.array(preds) == y
            checks.append(
                [
                    src,
                    mode,
                    subset,
                    kind,
                    len(y),
                    y.mean(),
                    ok.mean(),
                    (ok[y == 1].mean() + ok[y == 0].mean()) / 2,
                ]
            )


if __name__ == "__main__":
    rows = []
    coverage = []
    best = []
    checks = []
    saved = defaultdict(list)
    for t in ["ZL", "IT"]:
        rows.append(
            dict(source=t, model="observed", block=-1, **describe(manuscript(t)))
        )
        for h in ["all", "2", "3", "5"]:
            cover(t, h)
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
            assert len(s) == n
            for mode in [
                "clean",
                "erase",
                "merge_i",
                "merge_l",
                "merge_g",
                "odd",
                "first",
                "last",
            ]:
                seq = enc(s, w, mode)
                p = describe(seq)
                if mode.startswith("merge"):
                    assert all(not y or "B" in g for a, g, y in events(seq))
                    saved[src, mode].append(seq)
                    assert p["switch"] == ref["switch"]
                    counts = [g.count("B") for a, g, y in events(seq)]
                    p["ambiguous"] = np.mean(np.array(counts) >= 2)
                    p["lostbits"] = np.mean(np.maximum(0, np.array(counts) - 1))
                if mode == "clean":
                    ref = p
                rows.append(dict(source=src, model=mode, block=i, **p))
        start = finish
    for (src, mode), v in saved.items():
        test(src, mode, sum(v[:3], []), sum(v[3:], []))

    def save(d, f, cols):
        pd.DataFrame(d, columns=cols.split()).to_csv(f + ".tsv", sep="\t", index=False)

    save(best, "best", "tag hand k signs hits total missed")
    save(coverage, "coverage", "tag hand sign hits total share")
    save(
        checks, "prediction", "source model subset features n switch accuracy balanced"
    )
    df = pd.DataFrame(rows)
    df.to_csv("results.tsv", index=False, sep="\t")
    df.drop(columns="block").groupby(["source", "model"]).mean().to_csv(
        "means.tsv", sep="\t"
    )
