from experiment import *
from functools import lru_cache


def ways(c):
    return math.factorial(sum(c.values())) // math.prod(
        math.factorial(k) for k in c.values()
    )


def unrank(c, num):
    c = c.copy()
    s = []
    size = ways(c)
    for i in range(sum(c.values()), 0, -1):
        for w in sorted(c):
            width = size * c[w] // i
            if num < width:
                s.append(w)
                c[w] -= 1
                size = width
                break
            num -= width
    return s


def rank(c, s):
    c = c.copy()
    size = ways(c)
    num = 0
    for i, w in enumerate(s):
        n = len(s) - i
        num += sum(size * c[v] // n for v in c if v < w)
        size = size * c[w] // n
        c[w] -= 1
    return num


def secure_demo(data):
    # Pedagogical reproducible keys, NOT for actual secrecy.
    keys = random.Random(44055)
    x = [t["w"] for t in data]
    gs = buckets(data, "edge")
    sizes = [ways(Counter(x[i] for i in g)) for g in gs]
    width = sum(n.bit_length() - 1 for n in sizes)
    b = Path("caesar.txt").read_bytes()[: width // 8].rsplit(b" ", 1)[0]
    stream = "".join(format(a, "08b") for a in b).ljust(width, "0")
    assert width >= len(b) * 8
    k = 0
    record = []
    for j, (g, n) in enumerate(zip(gs, sizes)):
        if n == 1:
            continue
        c = Counter(x[i] for i in g)
        nb = n.bit_length() - 1
        val = int(stream[k : k + nb], 2)
        k += nb
        key = keys.randrange(n)
        r = (val + key) % n
        for i, w in zip(g, unrank(c, r)):
            x[i] = w
        record.append(dict(group=j, bits=nb, mod=n, key=key))
    save("demo_key", record)
    # Receive only output words, positions and key, reconstruct groups anew.
    received = [dict(t, w=w) for t, w in zip(data, x)]
    restored = decode(received, record)
    assert restored == b
    Path("decoded.txt").write_bytes(restored)
    print(
        "demo capacity",
        width,
        "bits, decoded",
        len(restored),
        "bytes,",
        len(restored.split()),
        "words",
        flush=True,
    )
    return x


def decode(data, keys):
    gs = buckets(data, "edge")
    stream = ""
    for r in keys:
        s = [data[i]["w"] for i in gs[int(r["group"])]]
        c = Counter(s)
        n = ways(c)
        assert n == int(r["mod"])
        v = (rank(c, s) - int(r["key"])) % n
        stream += format(v, "0%db" % int(r["bits"]))
    return bytes(
        int(stream[i : i + 8], 2) for i in range(0, len(stream) - 7, 8)
    ).rstrip(b"\0")


@lru_cache(None)
def edit(a, b):
    if len(a) > len(b):
        return edit(b, a)
    if len(a) == len(b):
        return sum(u != v for u, v in zip(a, b)) <= 1
    return len(b) == len(a) + 1 and any(b[:k] + b[k + 1 :] == a for k in range(len(b)))


def synth(data, method, seed):
    rng = random.Random(seed)
    x = [t["w"] for t in data]
    d = defaultdict(list)
    for r in data:
        d[r["page"], label(r["w"], "edge")].append(r["w"])
    for v in d.values():
        rng.shuffle(v)
    for i, t in enumerate(data):
        g = d[t["page"], label(t["w"], "edge")]
        j = len(g) - 1
        if len(g) > 1 and i > 0 and data[i - 1]["line"] == t["line"]:
            if method == "echo":
                prev = [
                    x[k]
                    for k in range(max(0, i - 4), i)
                    if data[k]["line"] == t["line"]
                ]
                cand = [k for k, w in enumerate(g) if any(edit(w, r) for r in prev)]
                if cand and rng.random() < 0.7:
                    j = rng.choice(cand)
            if method == "table":
                j = max(
                    range(len(g)),
                    key=lambda k: hashlib.blake2b(
                        (str(seed) + "|" + x[i - 1] + "|" + g[k]).encode(),
                        digest_size=8,
                    ).digest(),
                )
        x[i] = g.pop(j)
    return x


def verify(d, x, mode="edge"):
    assert len(d) == len(x)
    for g in buckets(d, mode):
        assert Counter(d[i]["w"] for i in g) == Counter(x[i] for i in g)
        for i in g:
            assert label(d[i]["w"], mode) == label(x[i], mode)


def make():
    data = read()
    vers = {}
    for k in ["random", "echo", "table", "message"]:
        x = secure_demo(data) if k == "message" else synth(data, k, 44210)
        verify(data, x)
        vers[k] = x
    save(
        "generated",
        [dict(**t, **{k: x[i] for k, x in vers.items()}) for i, t in enumerate(data)],
    )
    ans = []
    for k, x in vers.items():
        ans += simulate([dict(t, w=w) for t, w in zip(data, x)], k, "edge")
        save("synthetic_scores", ans)


if __name__ == "__main__":
    make()
