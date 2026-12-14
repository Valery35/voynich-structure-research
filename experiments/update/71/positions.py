from experiment import *

rows = []
for t in ["ZL", "IT"]:
    for hand in ["all", "2", "3", "5"]:
        d = [
            l.split()[3:]
            for l in open(t + ".txt")
            if hand == "all" or l.split()[1][2] == hand
        ]
        for name, pat in [
            ("ey", "ey"),
            ("edy", "edy"),
            ("other_e", "e(?!dy|y)"),
            ("extended", "e+d?y"),
            ("y", "y"),
            ("q", "q"),
        ]:
            counts = Counter()
            for w in d:
                s = "".join(w)
                edges = set(itertools.accumulate(map(len, w)))
                for m in re.finditer(pat, s):
                    counts["n"] += 1
                    counts["start"] += m.start() == 0 or m.start() in edges
                    counts["end"] += m.end() in edges
                    counts["cut"] += any(
                        i in edges for i in range(m.start() + 1, m.end())
                    )
            rows.append(
                [t, hand, name, *[counts[c] for c in ["n", "start", "end", "cut"]]]
            )
pd.DataFrame(rows, columns="source hand pattern n starts ends split".split()).to_csv(
    "positions.tsv", sep="\t", index=False
)
