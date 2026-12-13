from experiment import *
from generate import synth, verify


def recount(data, x):
    from collections import defaultdict

    sets = [defaultdict(set) for _ in range(2)]
    pairs = [[] for _ in range(2)]
    for i, t in enumerate(data):
        for j in range(max(0, i - 4), i):
            if t["line"] != data[j]["line"]:
                continue
            side = int(i - j > 1)
            a, b = x[j], x[i]
            key = t["sheet"]
            pairs[side].append((a, b, key))
            sets[side][a, b].add(key)
    out = []
    for side in [0, 1]:
        o = Counter()
        n = len(pairs[side])
        per = defaultdict(Counter)
        for a, b, key in pairs[side]:
            if a == b:
                continue
            v = int(bool(sets[side][a, b] - {key})) - int(
                bool(sets[side][b, a] - {key})
            )
            o[a, b] += v
            per[key][a, b] += v
        out.append((sum(o.values()) / n, o, n, per))
    return out


def run():
    rr = []
    for tag in ["ZL", "IT"]:
        d = read(tag)
        x = [t["w"] for t in d]
        for lag, (v, o, n, per) in enumerate(recount(d, x)):
            print("recount", tag, lag, n, v, flush=True)
            for (a, b), c in o.most_common():
                if c:
                    rr.append(
                        dict(
                            tag=tag,
                            lag=["1", "2-4"][lag],
                            first=a,
                            second=b,
                            net=c,
                            sheets=sum(bool(p[a, b]) for p in per.values()),
                        )
                    )
    save("contributions", rr)
    ans = []
    for tag in ["ZL", "IT"]:
        d = read(tag)
        for mode in ["partial", "length", "longedge"]:
            ans += simulate(d, tag, mode)
            save("extra", ans)


if __name__ == "__main__":
    run()
