from source import *


def enc(s):
    return s.replace("ch", "C").replace("sh", "H")


def dec(s):
    return s.replace("C", "ch").replace("H", "sh")


def stream(tag, rows=False):
    a = data(tag)
    info = []
    seq = []
    locations = []
    words = []
    limits = []
    for _, g in a.groupby("run" if rows else "seg"):
        r = g.iloc[0]
        ww = [enc(w) for w in g.word]
        loc = []
        bounds = []
        linepos = []
        for t, w in zip(g.itertuples(), ww):
            loc += [f"{t.loc}:{k+1}" for k in range(len(w))]
            bounds += [t.bound] + [""] * (len(w) - 1)
            linepos += [t.line] * len(w)
        info.append(
            (r.page, r.group, r.group[-1], r.group[0], r.group[1], int(r.sheet))
        )
        seq.append("".join(ww))
        locations.append(loc)
        words.append(ww)
        limits.append((bounds, linepos))
    return info, seq, locations, words, limits


def category(a, b):
    return ("same" if a[2] == b[2] else "cross") + (
        "_matched" if a[3:5] == b[3:5] and a[4] in "AB" else ""
    )


def build(tag, rows=False):
    info, seq, _, words, _ = stream(tag, rows)
    name = tag + ("_lines" if rows else "")
    with open("work/" + name + ".txt", "w") as f:
        for i, w in zip(info, words):
            print(i[0], i[1], i[5], *w, file=f)
    stats = []
    for r in range(1, 6):
        ix = [j for j, v in enumerate(info) if v[2] == str(r)]
        stats.append(
            [
                name,
                r,
                len(set(info[j][0] for j in ix)),
                len(set(info[j][5] for j in ix)),
                len(ix),
                sum(len(seq[j]) for j in ix),
                sum(max(0, len(seq[j]) - 16) for j in ix),
            ]
        )
    return stats


if __name__ == "__main__":
    save(
        build("ZL") + build("IT") + build("ZL", True),
        "coverage",
        "tag hand pages sheets segments signs starts17".split(),
    )
