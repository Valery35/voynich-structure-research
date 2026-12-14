import pandas as pd, numpy as np, random, re, itertools
from collections import defaultdict, Counter

rng = np.random.default_rng(6801)
rnd = random.Random(6801)


def manuscript(t):
    return ["".join(l.split()[3:]) for l in open(t + ".txt")]


def measure(ss):
    s = "|".join(ss)
    x = np.frombuffer(s.encode(), np.uint8)
    pos = np.flatnonzero(x == 124)
    p = {}
    for k in range(1, 8):
        same = x[:-k] == x[k:]
        for j in range(k + 1):
            idx = pos - j
            same[idx[(idx >= 0) & (idx < len(same))]] = False
        p["P" + str(k)] = same.sum() / sum(max(len(w) - k, 0) for w in ss)
    m = list(re.finditer("edy|ey", s))
    start = np.array([v.start() for v in m])
    end = np.array([v.end() for v in m])
    b = end - start - 2
    new = np.r_[True, np.diff(np.searchsorted(pos, start)) != 0]
    sw = np.diff(b) != 0
    gap = start[1:] - end[:-1]
    valid = ~new[1:]
    run = np.diff(np.r_[np.flatnonzero(new | np.r_[False, sw]), len(b)])
    follow = Counter(re.findall(r"(?=ii([^|]))", s))
    p["afterIImax"] = max(follow.values()) / sum(follow.values())
    p.update(
        N=len(x) - len(pos),
        sites=len(b),
        changes=sw[valid].sum(),
        one=b.mean(),
        switch=sw[valid].mean(),
        up=sw[valid & (b[:-1] == 0)].mean(),
        down=sw[valid & (b[:-1] == 1)].mean(),
        long=(run >= 5).mean(),
        maxrun=max(run),
        gap=np.median(gap[valid]),
        iin=s.count("iin") / len(re.findall(r"(?=ii[^|])", s)),
        ee=len(re.findall("(?=ee)", s)) / (len(x) - len(pos)),
        ii=len(re.findall("(?=ii)", s)) / (len(x) - len(pos)),
    )
    for a, z in [(0, 2), (3, 7), (8, 15), (16, 31), (32, 100000)]:
        mask = valid & (gap >= a) & (gap <= z)
        p["g" + str(a)] = sw[mask].mean()
        p["n" + str(a)] = mask.sum()
    return p


def euler(s):
    adj = defaultdict(list)
    for a, b in zip(s, s[1:]):
        adj[a].append(b)
    for a in adj:
        rnd.shuffle(adj[a])
    st = [s[0]]
    res = []
    while st:
        a = st[-1]
        if adj[a]:
            st.append(adj[a].pop())
        else:
            res.append(st.pop())
    t = "".join(res[::-1])
    assert Counter(zip(s, s[1:])) == Counter(zip(t, t[1:]))
    return t


def sources(words):
    s = "".join(words)
    yield "Dante", s
    yield "letters", "".join(rnd.sample(s, len(s)))
    yield "words", "".join(rnd.sample(words, len(words)))
    yield "pairs", euler(s)


key = pd.read_table("rules.tsv").query("mode==0").set_index("letter").B.to_dict()
key["e"] = "ey"
lut = np.array([key.get(chr(i), "") for i in range(128)])


def parity(trigger):
    acc = np.cumsum(trigger)
    return (acc - acc[starts][seg] + trigger[starts][seg]) % 2


def encode(model, rate=0.01):
    missing = drop < rate if model in ["sync", "delete"] else np.zeros(n, bool)
    trigger = x == 97
    if model == "sync":
        trigger = trigger & ~missing
    if model == "instruction":
        trigger = np.where(seg % 2 == 1, x == 111, trigger)
    bits = parity(trigger)
    if model == "state":
        bits = bits ^ (err < 0.05)
    out = lut[x].astype("U3")
    if model == "table":
        out[x == 114] = key["n"]
    out[(x == 101) & (bits == 1)] = "edy"
    out[missing] = ""
    return ["".join(y) for y in np.split(out, starts[1:])]


def reach():
    # one omission at a time, enumerate every candidate
    hits = x == 101
    right = np.cumsum(hits)
    rem = right[ends[seg] - 1] - right
    left = ends[seg] - np.arange(n) - 1
    for name, mask in [("any", x > 0), ("a", x == 97), ("other", x != 97)]:
        flip = (rem * (x == 97))[mask]
        lengths = (left * (x == 97))[mask]
        reachrows.append(
            dict(
                source=src,
                block=i,
                omission=name,
                n=len(flip),
                visible=(flip > 0).mean(),
                mean=flip.mean(),
                p50=np.median(flip),
                p90=np.quantile(flip, 0.9),
                maximum=max(flip),
                letters=lengths.mean(),
            )
        )
    if src == "Dante" and i == 0:
        for j in np.flatnonzero((rem == 5) & (x == 97) & (left < 55)):
            a = starts[seg[j]]
            z = ends[seg[j]]
            if j - a < 10 or z - a > 90:
                continue
            ps = np.flatnonzero(x[a:z] == 101) + a
            if min(ps) > j:
                continue
            bits = parity(x == 97)[ps]
            with open("example.txt", "w") as f:
                print(s[a:j] + "[" + s[j] + "]" + s[j + 1 : z], file=f)
                print(
                    "clean",
                    "".join(map(str, bits)),
                    "sync",
                    "".join(map(str, bits ^ (ps > j))),
                    file=f,
                )
                for skip in [False, True]:
                    print(
                        " ".join(
                            (
                                (
                                    "edy"
                                    if bits[list(ps).index(k)] ^ (skip and k > j)
                                    else "ey"
                                )
                                if c == "e"
                                else key[c]
                            )
                            for k, c in enumerate(s[a:z], a)
                            if not (skip and k == j)
                        ),
                        file=f,
                    )
            break


rows = []
reachrows = []
for t in ["ZL", "IT"]:
    rows.append(dict(source=t, block=0, model="observed", **measure(manuscript(t))))
lengths = np.maximum(
    1, np.rint(np.array(list(map(len, manuscript("ZL")))) / 1.72338).astype(int)
)
ends = np.cumsum(lengths)
starts = ends - lengths
n = int(ends[-1])
seg = np.repeat(np.arange(len(lengths)), lengths)
words = [w for l in open("dante.txt") for w in l.split()[3:]]
start = 0
for i in range(6):
    finish = start
    total = 0
    while total < n:
        total += len(words[finish])
        finish += 1
    drop = rng.random(n)
    err = rng.random(n)
    if total > n:
        last = words[finish - 1]
        words[finish - 1] = last[: len(last) - (total - n)]
    for src, s in sources(words[start:finish]):
        s = s[:n]
        x = np.frombuffer(s.encode(), np.uint8)
        reach()
        if i == 0 and src == "Dante":
            from parity import check

            for q in ["clean", "sync", "delete", "state", "instruction", "table"]:
                check(encode(q), np.arange(len(starts)) % 2).to_csv(
                    q + "_parity.tsv", sep="\t", index=False
                )
        for model in [
            "clean",
            "table",
            "state",
            "instruction",
            "delete",
            "sync",
            "sync003",
            "sync03",
            "sync10",
        ]:
            ss = (
                encode(
                    "sync", {"sync003": 0.003, "sync03": 0.03, "sync10": 0.10}[model]
                )
                if model.startswith("sync0") or model == "sync10"
                else encode(model)
            )
            rows.append(dict(source=src, block=i, model=model, **measure(ss)))
    start = finish
print(n, start)
df = pd.DataFrame(rows)
df.to_csv("results.tsv", index=False, sep="\t")
df.drop(columns="block").groupby(["source", "model"]).mean().to_csv(
    "means.tsv", sep="\t"
)
pd.DataFrame(reachrows).to_csv("reach.tsv", index=False, sep="\t")
