from study import *

rand = random.Random(7090)
rows = []
start = 0
for i in range(6):
    finish = start
    total = 0
    while total < n:
        total += len(words[finish])
        finish += 1
    if total > n:
        words[finish - 1] = words[finish - 1][: n - total]
    w = words[start:finish]
    s = "".join(w)
    q = [c for c in s if c != "e"]
    rand.shuffle(q)
    u = "".join("e" if c == "e" else q.pop() for c in s)
    seq, orig, g = encode(u, w, "merge")
    ref = encode(s, w, "merge")[0]
    assert [re.findall("edy|ey", x) for x in ref] == [
        re.findall("edy|ey", x) for x in seq
    ]
    assert Counter(u) == Counter(s)
    if not i:
        open("frozen_example.txt", "w").write(s[:160] + "\n" + u[:160] + "\n")
    p = describe(seq)
    for method, ww in split(seq, orig, g, i):
        rows.append(
            dict(
                source="frozen",
                model="merge",
                spacing=method,
                block=i,
                **p,
                **records(seq, ww)
            )
        )
    start = finish
df = pd.DataFrame(rows)
df.to_csv("frozen.tsv", index=False, sep="\t")
a = pd.concat([pd.read_table("results.tsv"), df])
a = a[(a.model == "observed") | ((a.model == "merge") & (a.spacing == "guard"))]
print(
    a.groupby("source")[
        [
            "one",
            "switch",
            "up",
            "down",
            "g0",
            "discord",
            "length",
            "unique1k",
            "adj",
            "top",
        ]
    ]
    .mean()
    .round(5)
    .to_string()
)
