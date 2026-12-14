import numpy as np, csv, itertools as it, collections as co
from pathlib import Path

rng = np.random.default_rng(103)
F = [
    ["ain", "aiin", "dain", "daiin"],
    ["okey", "okeey", "qokey", "qokeey"],
    ["okedy", "okeedy", "qokedy", "qokeedy"],
    ["otey", "oteey", "qotey", "qoteey"],
    ["otedy", "oteedy", "qotedy", "qoteedy"],
    ["chey", "cheey", "chedy", "cheedy"],
    ["shey", "sheey", "shedy", "sheedy"],
]
D = {w: (j, i) for j, g in enumerate(F) for i, w in enumerate(g)}


def read(f):
    return csv.DictReader(open(f + ".tsv"), delimiter="\t")


def table(f, h):
    w = csv.writer(open(f + ".tsv", "w"), delimiter="\t", lineterminator="\n")
    w.writerow(h.split())
    return w.writerow


b = {x["page"]: (x["Q"], x["B"]) for x in read("pages")}
cycles = []
for p in it.permutations([1, 2, 3]):
    q = (0,) + p
    cycles.append([q[(q.index(i) + 1) % 4] for i in range(4)])
C = np.array(cycles)
gray = np.where(np.isin(C ^ np.arange(4), [1, 2]).all(1))[0]
assert len(gray) == 2
names = "forward reverse cycle gray oneBit repeat mode markov".split()
stat = table("stats", "tag test model n correct accuracy null low high upper lower")
detail = table(
    "detail",
    "tag test group name n forward reverse cycle gray oneBit repeat mode markov",
)
events = table("events", "tag Q B page hand line pos family form state")
pred = table(
    "predictions",
    "tag test page hand line pos family prevForm actual forward reverse cycle gray mode markov",
)
raw = table("null", "tag test rep n " + " ".join(names))
for tag in ["ZL", "IT"]:
    obs = []
    for r in read("lines"):
        if r["tag"] != tag:
            continue
        p = r["page"]
        h = int(r["hand"])
        for i, w in enumerate(r["original"].split(), 1):
            if w in D:
                j, v = D[w]
                obs.append((p, h, int(r["line"]), i, j, v, w))
                events([tag, *b[p], p, h, r["line"], i, F[j][0], w, format(v, "02b")])
    groups = co.defaultdict(list)
    pages = co.defaultdict(list)
    for i, (p, h, l, pos, j, v, w) in enumerate(obs):
        groups[p, h, j].append(i)
        pages[p, h].append(i)
    folds = sorted(set(b[p] for p, *_ in obs))
    B = len(folds)
    fold, hand, f, y = np.array(
        [(folds.index(b[p]), h, j, v) for p, h, l, pos, j, v, w in obs]
    ).T
    # Shuffle within the same page, hand and family. Reuse each null text for all tests.
    N = 2000
    Y = np.tile(y, (N, 1)).astype("int8")
    for g in groups.values():
        if len(g) > 1:
            Y[1:, g] = y[g][rng.random((N - 1, len(g))).argsort(axis=1)]

    def edges(blocks):
        return np.array([(a, z) for g in blocks for a, z in zip(g, g[1:])]).T

    a, z = edges(groups.values())
    c, d = edges(pages.values())
    m = f[c] != f[d]
    print(tag, len(y), B, len(z), sum(m), flush=True)
    for test, ii, jj in [
        ("local", a, z),
        ("ain", a[f[z] == 0], z[f[z] == 0]),
        ("changes", a, z),
        ("shared", c[m], d[m]),
    ]:
        # Rules are fitted separately per family, or pooled across switches.
        nf = 1 if test == "shared" else len(F)
        cat = f[jj] % nf
        key = fold[jj] * nf + cat

        def fit(x, t, keep):
            n = np.bincount(
                (key * 16 + x * 4 + t)[keep], minlength=B * nf * 16
            ).reshape(B, nf, 4, 4)
            train = (n.sum(0) - n).reshape(-1, 4, 4)
            scores = train[:, np.arange(4), C].sum(-1)
            cy = C[scores.argmax(1)[key], x]
            gr = C[gray[scores[:, gray].argmax(1)[key]], x]
            # Hand-specific mode from all individual events. Counts unchanged by permutation.
            md = mode.copy()
            if test == "changes":
                counts = base.copy()
                counts[np.arange(len(x)), x] = -1
                md = counts.argmax(1)
            mk = train[key, x].argmax(1)
            # Fall back to the baseline when no transitions were observed.
            mk = np.where(train[key, x].sum(1) > 0, mk, md)
            choices = [(x + 1) % 4, (x + 3) % 4, cy, gr, md, mk]
            hits = np.column_stack(
                [
                    *(t == u for u in choices[:4]),
                    np.isin(t ^ x, [1, 2]),
                    t == x,
                    t == md,
                    t == mk,
                ]
            )
            return hits, choices

        cnt = np.bincount(
            (fold * 6 + hand) * 28 + f * 4 + y, minlength=B * 6 * 28
        ).reshape(B, 6, 7, 4)
        base = (cnt.sum(0) - cnt)[fold[jj], hand[jj], f[jj]]
        fallback = (cnt.sum((0, 1)) - cnt.sum(1))[fold[jj], f[jj]]
        base = np.where(base.sum(1)[:, None] > 0, base, fallback)
        mode = base.argmax(1)
        rates = []
        for k, row in enumerate(Y):
            x = row[ii].astype(int)
            t = row[jj].astype(int)
            keep = (x != t) if test == "changes" else np.ones(len(x), bool)
            hits, choices = fit(x, t, keep)
            n = keep.sum()
            s = hits[keep].sum(0)
            raw([tag, test, k, n, *s])
            rates.append(s / n)
            if k:
                continue
            real = s
            size = n
            for group, ids in [
                ("hand", hand[jj]),
                ("family", f[jj]),
                ("fold", fold[jj]),
            ]:
                for val in np.unique(ids):
                    mask = keep & (ids == val)
                    label = (
                        F[val][0]
                        if group == "family"
                        else "-".join(folds[val]) if group == "fold" else val
                    )
                    detail([tag, test, group, label, mask.sum(), *hits[mask].sum(0)])
            for i in np.flatnonzero(keep):
                p, h, l, pos, j, v, w = obs[jj[i]]
                pred(
                    [
                        tag,
                        test,
                        p,
                        h,
                        l,
                        pos,
                        F[j][0],
                        obs[ii[i]][-1],
                        w,
                        *[F[j][u[i]] for u in choices],
                    ]
                )
        v = np.array(rates)
        for j, name in enumerate(names):
            r0 = v[0, j]
            r = v[1:, j]
            stat(
                [
                    tag,
                    test,
                    name,
                    size,
                    real[j],
                    r0,
                    r.mean(),
                    *np.quantile(r, [0.025, 0.975]),
                    (1 + sum(r >= r0)) / N,
                    (1 + sum(r <= r0)) / N,
                ]
            )
