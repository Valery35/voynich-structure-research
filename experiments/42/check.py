from collections import Counter, defaultdict
import csv, statistics
from pathlib import Path


def save(name, rows):
    with open(name + ".tsv", "w") as f:
        t = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter="\t")
        t.writeheader()
        t.writerows(rows)


def read(tag):
    rows = list(csv.DictReader(open("tokens_" + tag + ".tsv"), delimiter="\t"))
    for row in rows:
        row["sheet"] = (row["Q"], row["B"])
        row["hand"] = row["group"][2]
        row["currier"] = row["group"][1]
    return rows


def linked(a, b):
    return (
        a
        and b
        and a["word"]
        and b["word"]
        and a["page"] == b["page"]
        and a["line"] == b["line"]
        and a["seg"] == b["seg"]
        and int(a["pos"]) + 1 == int(b["pos"])
    )


summary = []
cases = []
breaks = []
boundaries = []
tests = []
for tag in ["ZL", "IT", "join"]:
    data = read(tag)
    words = [t for t in data if t["word"]]
    groups = defaultdict(list)
    for t in words:
        for k in ["all", t["currier"], t["hand"]]:
            groups[k].append(t["word"])
    for k, w in groups.items():
        starts = Counter(s[0] for s in w)
        total = Counter("".join(w))
        for j in ("dsyq" if k != "all" else sorted(total)):
            if total[j]:
                summary.append(
                    dict(
                        tag=tag,
                        group=k,
                        letter=j,
                        words=len(w),
                        total=total[j],
                        start=starts[j],
                        inner=total[j] - starts[j],
                        precision=starts[j] / total[j],
                        coverage=starts[j] / len(w),
                        single=w.count(j),
                        multi=sum(s.count(j) > 1 for s in w),
                    )
                )
        if k == "all":
            for j in ["d", "q", "dsyq"]:
                parts = [
                    s[i:r]
                    for s in w
                    for idx in [
                        [0] + [i for i in range(1, len(s)) if s[i] in j] + [len(s)]
                    ]
                    for i, r in zip(idx, idx[1:])
                ]
                assert "".join(parts) == "".join(w)
                breaks.append(
                    dict(
                        tag=tag,
                        letters=j,
                        added=len(parts) - len(w),
                        new_count=len(parts),
                        one_char=sum(len(s) == 1 for s in parts),
                        types=len(set(parts)),
                        original_types=len(set(w)),
                        old_single=sum(len(s) == 1 for s in w),
                    )
                )
    # Same left/right chunks recur as two contiguous tokens on an entirely different bifolio?
    voc = defaultdict(set)
    pairs = defaultdict(set)
    strict = defaultdict(set)
    for i, t in enumerate(data):
        s = t["word"]
        b = t["sheet"]
        if not s:
            continue
        voc[s].add(b)
        if i and linked(data[i - 1], t):
            key = (data[i - 1]["word"], s)
            pairs[key].add(b)
            if t["bound"] == ".":
                strict[key].add(b)

    def found(d, k, b):
        return int(bool(d.get(k, set()) - {b}))

    edges = defaultdict(Counter)
    for i, t in enumerate(data):
        s = t["word"]
        b = t["sheet"]
        for j, x in enumerate(s):
            if x not in "dq":
                continue
            if x == "d" and (j > 0 or (i > 0 and linked(data[i - 1], t))):
                prev = s[j - 1] if j else data[i - 1]["word"][-1]
                for k in ["all", s[j:]]:
                    edges[(k, prev)]["inner" if j else "start"] += 1
                    if not j and t["bound"] == ".":
                        edges[(k, prev)]["clear"] += 1
            if j == 0:
                continue
            a = s[:j]
            r = s[j:]
            record = dict(
                tag=tag,
                page=t["page"],
                line=t["line"],
                pos=t["pos"],
                hand=t["hand"],
                currier=t["currier"],
                letter=x,
                word=s,
                offset=j,
                left=a,
                right=r,
            )
            for dir, z in [("before", j), ("after", j + 1)]:
                A, B = s[:z], s[z:]
                record[dir + "_legal"] = int(bool(B))
                record[dir + "_left"] = found(voc, A, b)
                record[dir + "_both"] = found(voc, A, b) * found(voc, B, b)
                record[dir + "_pair"] = found(pairs, (A, B), b)
                record[dir + "_firm"] = found(strict, (A, B), b)
            cases.append(record)
    for (end, prev), counts in edges.items():
        boundaries.append(
            dict(
                tag=tag,
                tail=end,
                previous=prev,
                inside=counts["inner"],
                separate=counts["start"],
                clear=counts["clear"],
            )
        )
    for x in ("d", "q"):
        subset = [r for r in cases if r["tag"] == tag and r["letter"] == x]
        for k in [
            "all",
            "nonfinal",
            "dy",
            "daiin",
            "dar",
            "dal",
            "dain",
            "other",
            "qo",
        ]:
            select = [
                r
                for r in subset
                if k == "all"
                or (k == "nonfinal" and r["after_legal"])
                or (k == "other" and r["right"] not in ["d", "dy"])
                or r["right"] == k
            ]
            if not select:
                continue
            tests.append(
                dict(
                    tag=tag,
                    letter=x,
                    tail=k,
                    n=len(select),
                    distinct=len(set((r["word"], r["offset"]) for r in select)),
                    **{
                        col: sum(r[col] for r in select)
                        for col in record
                        if col.startswith(("before_", "after_"))
                    }
                )
            )
save("letters", summary)
save("split", breaks)
save("sites", cases)
save("edges", boundaries)
save("evidence", tests)
