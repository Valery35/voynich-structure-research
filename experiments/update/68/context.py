from parity import *

rows = []
for t in ["ZL", "IT"]:
    for hand in ["all", "2", "3", "5"]:
        w = [
            l.split()
            for l in open(t + ".txt")
            if hand == "all" or l.split()[1][2] == hand
        ]
        ss = ["".join(l[3:]) for l in w]
        split = [int(l[2]) % 2 for l in w]
        tab = check(ss, split)
        for k, g in tab.groupby("size"):
            rows.append([t, hand, *g.nlargest(1, "trainBA").values[0]])
        d = Counter()
        for s in ss:
            m = list(re.finditer("edy|ey", s))
            for a, b in zip(m, m[1:]):
                d[a.group(), s[a.end() : b.start()], b.group()] += 1
        keys = set((a, b) for a, b, c in d)
        print(
            t,
            hand,
            sum(d.values()),
            sum(min(d[a, b, "ey"], d[a, b, "edy"]) for a, b in keys),
            d["edy", "qoke", "ey"],
            d["edy", "qoke", "edy"],
        )
pd.DataFrame(rows, columns=["tag", "hand", *tab.columns]).to_csv(
    "hands.tsv", sep="\t", index=False
)
