from base import *


def events(seq):
    for s in seq:
        m = list(re.finditer("edy|ey", s))
        for a, b in zip(m, m[1:]):
            yield a.group(), s[a.end() : b.start()], int(a.group() != b.group())


def describe(seq):
    p = measure(seq)
    d = defaultdict(lambda: [0, 0])
    for a, s, v in events(seq):
        d[a, s][v] += 1
    p["trans"] = sum(map(sum, d.values()))
    p["floor"] = sum(min(v) for v in d.values()) / p["trans"]
    p["discord"] = sum(x * y for x, y in d.values()) / sum(
        (x + y) * (x + y - 1) / 2 for x, y in d.values()
    )
    return p


def sources(w):
    s = "".join(w)
    yield "Dante", s, w
    yield "letters", "".join(rnd.sample(s, len(s))), w
    q = rnd.sample(w, len(w))
    yield "words", "".join(q), q
    yield "pairs", euler(s), w
