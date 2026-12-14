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


key = pd.read_table("rules.tsv").query("mode==0").set_index("letter").B.to_dict()
key["e"] = "ey"
key["y"] = "SZ"  # reserve B for a and its collision partner
lut = np.array([key.get(chr(i), "") for i in range(128)])
lengths = np.maximum(
    1, np.rint(np.array(list(map(len, manuscript("ZL")))) / 1.72338).astype(int)
)
ends = np.cumsum(lengths)
starts = ends - lengths
n = int(ends[-1])
seg = np.repeat(np.arange(len(lengths)), lengths)
words = [w for l in open("dante.txt") for w in l.split()[3:]]
