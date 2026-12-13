from blocks import *
from itertools import combinations


def run():
    rows = []
    cond = []
    pairsample = []
    for tag in ["ZL", "IT"]:
        data = read(tag)
        arr = collect(data)
        for m, u in arr.items():
            for rule in [
                "all",
                "distinct",
                "long",
                "longDistinct",
                "noBridge",
                "trim4",
                "trim6",
                "trim8",
                "trim10",
            ]:
                group = defaultdict(list)
                z = int(rule[4:]) if rule.startswith("trim") else 0
                for r in u:
                    L = r["L"]
                    if rule.startswith("long") and L < 15:
                        continue
                    if rule == "noBridge" and 2 in r["right" if m == "q" else "left"]:
                        continue
                    if z and L < 2 * z + 6:
                        continue
                    p = frozenset(i for i in r["left"] if z < i < L - z)
                    if not p:
                        continue
                    group[L, len(p)].append((r, p))
                comp = defaultdict(list)
                for (L, K), t in group.items():
                    for (a, i), (b, j) in combinations(t, 2):
                        if a["hand"] == b["hand"]:
                            continue
                        if rule not in ["all", "long"] and a["block"] == b["block"]:
                            continue
                        pair = "".join(sorted([str(a["hand"]), str(b["hand"])]))
                        obs = len(i & j) / K
                        base = K / (L - 1 - 2 * z)
                        for key in ["all", pair]:
                            comp[key].append(
                                (
                                    obs,
                                    base,
                                    obs == 1,
                                    L,
                                    a["block"] == b["block"],
                                    a["sheet"] != b["sheet"],
                                )
                            )
                        if (
                            tag == "ZL"
                            and rule == "longDistinct"
                            and m == "q"
                            and obs == 1
                            and K >= 2
                            and len(i & {4, 5, 6})
                            and L - 2 in i
                        ):
                            pairsample.append(
                                dict(
                                    pair=pair,
                                    L=L,
                                    K=K,
                                    p=sorted(i),
                                    page1=a["page"],
                                    line1=a["line"],
                                    text1=a["block"],
                                    page2=b["page"],
                                    line2=b["line"],
                                    text2=b["block"],
                                )
                            )
                for pair, x in comp.items():
                    t = np.array(x)
                    o, b, ex, le, eq, sep = t.mean(0)
                    rows.append(
                        dict(
                            tag=tag,
                            mark=m,
                            filter=rule,
                            pair=pair,
                            n=len(x),
                            overlap=o,
                            random=b,
                            excess=o - b,
                            exact=ex,
                            same_text=eq,
                            mean_length=le,
                            separateSheets=sep,
                        )
                    )
        # No word spaces used. Restrict to transitions after y in same line.
        counters = defaultdict(Counter)
        for lines in data:
            for l in lines:
                t = l[0]
                s = "".join(w["word"] for w in l)
                for i in range(2, len(s)):
                    if s[i - 1] == "y":
                        counters[
                            t["page"],
                            t["line"],
                            t["seg"],
                            t["group"][2],
                            int(t["Q"]) * 100 + int(t["B"]),
                        ][s[i] == "q", s[i - 2] == "d"] += 1
        for hand in ["all", *"12345"]:
            bysheet = defaultdict(lambda: np.zeros(3))
            for (_, _, _, h, sheet), c in counters.items():
                if hand not in (h, "all"):
                    continue
                a, b = c[1, 1], c[1, 0]
                d, e = c[0, 1], c[0, 0]
                n = a + b + d + e
                if not (a + b) * (d + e):
                    continue
                bysheet[sheet] += (
                    np.array([a * (d + e), d * (a + b), (a + b) * (d + e)]) / n
                )
            xx = np.stack(list(bysheet.values()))
            pos, neg, w = xx.sum(0)
            rng = np.random.default_rng(433)
            sims = rng.choice([-1, 1], (9999, len(xx))) @ (xx[:, 0] - xx[:, 1])
            p = (1 + sum(abs(sims) >= abs(pos - neg) - 1e-8)) / 10000
            cond.append(
                dict(
                    tag=tag,
                    hand=hand,
                    sheets=len(xx),
                    dy_before_q=pos / w,
                    dy_before_other=neg / w,
                    diff=(pos - neg) / w,
                    p=p,
                )
            )
    save("comparisons", rows)
    save("after_y", cond)
    save("matches", pairsample)
    ref = list(csv.DictReader(open("permutation.tsv"), delimiter="\t"))
    for r in rows:
        if r["filter"] == "all" and r["pair"] == "all":
            key = next(
                t
                for t in ref
                if t["tag"] == r["tag"]
                and t["mode"] == "full"
                and t["mark"] == r["mark"]
                and t["metric"] == "overlap"
            )
            assert abs(r["overlap"] - float(key["actual"])) < 1e-8 and r["n"] == int(
                key["pairs"]
            )


if __name__ == "__main__":
    run()
