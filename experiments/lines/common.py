import numpy as np, csv, collections as co


def table(n, h):
    w = csv.writer(open(n + ".tsv", "w"), delimiter="\t", lineterminator="\n")
    w.writerow(h.split())
    return w.writerow


def rows(n):
    return csv.DictReader(open(n + ".tsv"), delimiter="\t")


B = {r["page"]: r["Q"] + "-" + r["B"] for r in rows("pages")}
names = ["q", "d", "ee", "ii"]


def bits(w):
    return [int(w.startswith("q")), int("d" in w), int("ee" in w), int("ii" in w)]


def data(t):
    v = []
    grp = co.defaultdict(list)
    for r in rows("lines"):
        if r["tag"] != t:
            continue
        p, h, l, c = r["page"], int(r["hand"]), int(r["line"]), r["currier"]
        w = r["original"].split()
        x = np.array(list(map(bits, w)))
        if len(w) < 6:
            continue
        grp[p, h].append(len(v))
        v.append((p, h, l, c, w, x))
    return v, grp


def info(v):
    return (
        np.array([B[r[0]] for r in v]),
        np.array([r[1] for r in v]),
        np.array([r[2] for r in v]),
    )
