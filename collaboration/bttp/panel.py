from collections import Counter
import csv
from pathlib import Path

folder = Path(__file__).resolve().parent


def grams(w, n):
    return zip(*(w[i:] for i in range(n)))


def score(pages):
    B = {}
    T = {}
    count = Counter()
    for f in faces:
        B[f] = set(g for w in pages[f] for g in grams(w, 2) if "?" not in g)
        T[f] = Counter(g for w in pages[f] for g in grams(w, 3) if "?" not in g)
        count.update(T[f])

    def shared(S):
        return set.intersection(*(B[f] for f in S))

    cc = ("chol", "chol")
    cd = ("chol", "daiin")
    target = cc + ("daiin",)
    return [
        sum(bool(shared(S)) for S in sheets.values()),
        sum(cc in B[f] and cd in B[f] for f in faces),
        count[target],
        sum(len([g for g, v in T[f].items() if v >= 2]) for f in faces),
        sum(
            bool(
                (set(grams(x, 3)) & set(grams(y, 3)))
                - {g for g in grams(x, 3) if "?" in g}
            )
            for f in faces
            for x, y in zip(pages[f], pages[f][1:])
        ),
        count[("chol",) * 3],
        count[("daiin", "qotchy", "qotor")],
        sum(bool(T[f][target] >= 2) for f in faces),
    ]


faces = [
    r["folio"]
    for r in csv.DictReader(
        open(folder / "pages.tsv", encoding="utf-8-sig"), delimiter="\t"
    )
    if r["version"] == "ZL"
]
sheets = {
    r["sheet"]: r["folios"].split()
    for r in csv.DictReader(
        open(folder / "sheets.tsv", encoding="utf-8-sig"), delimiter="\t"
    )
    if r["version"] == "ZL"
}
fields = [
    "sheets_any_shared_pair",
    "both_pairs_pages",
    "chol_chol_daiin",
    "page_triple_repeats",
    "adjacent_lines_any_triple",
    "chol_x3",
    "daiin_qotchy_qotor",
    "two_target_hits_same_page",
]


def ranks(file, books):
    """Descriptive slope only. Rank ties ordered lexically. Compare fixed ranks on the same faces."""
    import math, statistics

    with open(folder / file, "w", newline="") as h:
        out = csv.writer(h, delimiter="\t", lineterminator="\n")
        out.writerow(
            [
                "book",
                "tokens",
                "types",
                "rank",
                "form",
                "count",
                "count_if_first_over_rank",
                "slope_10_200",
            ]
        )
        for key, pages in books.items():
            counts = Counter(
                x for f in faces for w in pages[f] for x in w if x and x != "?"
            )
            ordered = sorted(counts, key=lambda x: (-counts[x], x))
            beta = statistics.linear_regression(
                [math.log(i) for i in range(10, 201)],
                [math.log(counts[ordered[i - 1]]) for i in range(10, 201)],
            ).slope
            for i, x in enumerate(ordered[:200], 1):
                out.writerow(
                    [
                        key,
                        counts.total(),
                        len(counts),
                        i,
                        x,
                        counts[x],
                        round(counts[ordered[0]] / i, 3),
                        round(beta, 5),
                    ]
                )
