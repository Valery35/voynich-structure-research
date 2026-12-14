from common import *


def encode(s, w, model):
    x = np.frombuffer(s.encode(), np.uint8)
    ln = np.array(list(map(len, w)))
    j = ln.cumsum() - 1
    out = lut[x].astype("U3")
    if model in ["merge", "toggleMerge", "all"]:
        out[x == 105] = "B"
    if model in ["direct", "merge", "all"]:
        bit = np.repeat(ln % 2, ln)
    else:
        mark = x == 97
        if model in ["toggle", "toggleMerge"]:
            mark = np.zeros(n, bool)
            mark[j] = ln % 2
        before = np.r_[0, mark.cumsum()[:-1]]
        bit = (before - before[starts][seg]) % 2
    out[(x == 101) & (bit == 1)] = "edy"
    out = out.tolist()
    if model in ["pad", "all"]:
        for k, l in zip(j, ln):
            out[k] += "d" * (l // 3)
    boundary = set(j + 1)
    seq = []
    original = []
    guard = []
    for a, z in zip(starts, ends):
        line = []
        g = []
        u = v = ""
        for k in range(a, z):
            v += out[k]
            u += out[k]
            if k + 1 in boundary:
                line.append(u)
                u = ""
            if len(v) >= 4 or "y" in out[k]:
                g.append(v)
                v = ""
        if u:
            line.append(u)
        if v:
            g.append(v)
        original.append(line)
        guard.append(g)
        seq.append("".join(line))
    return seq, original, guard


def split(seq, original, guard, i):
    yield "source", original
    yield "five", [re.findall(".{1,5}", s) for s in seq]
    yield "guard", guard
    rand = random.Random(7080 + i)
    lines = []
    for s, r in zip(seq, guard):
        lengths = list(map(len, r))
        rand.shuffle(lengths)
        k = 0
        ws = []
        for l in lengths:
            ws.append(s[k : k + l])
            k += l
        lines.append(ws)
    yield "shuffled", lines


def records(ss, ww):
    flat = list(itertools.chain.from_iterable(ww))
    f = len(flat)
    size = np.fromiter(map(len, flat), int)
    adj = sum(a == b for line in ww for a, b in zip(line, line[1:]))
    nmatch = ending = broken = 0
    for s, line in zip(ss, ww):
        assert "".join(line) == s
        edges = set(itertools.accumulate(map(len, line)))
        for m in re.finditer("edy|ey", s):
            nmatch += 1
            cut = m.start() + 1 in edges or (len(m[0]) == 3 and m.start() + 2 in edges)
            broken += cut
            ending += not cut and m.end() in edges
    return dict(
        records=f,
        length=size.mean(),
        sd=size.std(),
        adj=adj / (f - len(ww)),
        unique1k=np.mean(
            [len(set(flat[j : j + 1000])) for j in range(0, f - 999, 1000)]
        ),
        end=ending / nmatch,
        split=broken / nmatch,
        top=Counter(flat).most_common(1)[0][1] / f,
    )


def run(i, w):
    rows = []
    for src, s, ws in sources(w):
        for model in ["base", "direct", "pad", "merge", "toggle", "toggleMerge", "all"]:
            seq, original, guard = encode(s, ws, model)
            p = describe(seq)
            if model == "direct":
                ref = p
            if model == "merge":
                assert p["switch"] == ref["switch"] and p["one"] == ref["one"]
            for method, ww in split(seq, original, guard, i):
                row = records(seq, ww)
                rows.append(
                    dict(source=src, model=model, spacing=method, block=i, **p, **row)
                )
                if i == 0 and src == "Dante" and model == "merge":
                    with open("example.txt", "a") as f:
                        if method == "source":
                            print("input", " ".join(ws[:18]), file=f)
                        print(method, " ".join(ww[0])[:160], file=f)
    return rows


if __name__ == "__main__":
    rows = []
    for t in ["ZL", "IT"]:
        seq = manuscript(t)
        ww = [l.split()[3:] for l in open(t + ".txt")]
        rows.append(
            dict(
                source=t,
                model="observed",
                spacing="observed",
                block=-1,
                **describe(seq),
                **records(seq, ww)
            )
        )
    start = 0
    open("example.txt", "w").close()
    for i in range(6):
        finish = start
        total = 0
        while total < n:
            total += len(words[finish])
            finish += 1
        if total > n:
            words[finish - 1] = words[finish - 1][: n - total]
        rows += run(i, words[start:finish])
        start = finish
        print(i, flush=True)
        df = pd.DataFrame(rows)
        df.to_csv("results.tsv", index=False, sep="\t")
        df.drop(columns="block").groupby(["source", "model", "spacing"]).mean().to_csv(
            "means.tsv", sep="\t"
        )
