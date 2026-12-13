from generate import *


def run():
    data = read()
    # Repeated keys and identical group inventory. Compare zero payload with Caesar.
    gs = buckets(data, "edge")
    ref = Path("decoded.txt").read_bytes()
    bits = "".join(format(a, "08b") for a in ref)
    start = 0
    slots = []
    for g in gs:
        c = Counter(data[i]["w"] for i in g)
        n = ways(c)
        if n == 1:
            continue
        width = n.bit_length() - 1
        val = int(bits[start : start + width].ljust(width, "0"), 2)
        start += width
        slots.append((g, c, n, val, {} if n < 300 else None))
    inp, _, _ = encode(data, "edge")
    raw = subprocess.run(
        ["./engine", "999"], input=inp, capture_output=True, check=True, text=True
    ).stdout
    rr = np.loadtxt(io.StringIO(raw), skiprows=1, dtype=int).reshape(-1, 2, 7)
    null = rr[1:, :, 4] - rr[1:, :, 5]
    words = [t["w"] for t in data]
    ids = {}
    info = [line[line.index(" ") :] for line in inp.splitlines()]
    out = []
    for r in range(200):
        rng = random.Random(44055 if r == 0 else 218488 + r)
        a = words.copy()
        b = words.copy()
        for g, c, n, val, cache in slots:
            key = rng.randrange(n)
            for x, num in ((a, key), (b, (key + val) % n)):
                if cache is not None and num in cache:
                    seq = cache[num]
                else:
                    seq = unrank(c, num)
                    if cache is not None:
                        cache[num] = seq
                for i, w in zip(g, seq):
                    x[i] = w
        if r == 0:
            assert b == [
                v["message"]
                for v in csv.DictReader(open("generated.tsv"), delimiter="\t")
            ]
        for k, x in [("empty", a), ("message", b)]:
            inp = "\n".join(
                str(ids.setdefault(w, len(ids) + 1)) + suffix
                for w, suffix in zip(x, info)
            )
            raw = subprocess.run(
                ["./engine", "0"], input=inp, text=True, capture_output=True, check=True
            ).stdout
            tab = np.loadtxt(io.StringIO(raw), skiprows=1, dtype=int)
            obs = tab[:, 4] - tab[:, 5]
            p = (1 + (null >= obs).sum(0)) / 1000
            out.append(
                dict(
                    trial=r,
                    kind=k,
                    adjacent=obs[0] / tab[0, 3],
                    further=obs[1] / tab[1, 3],
                    p1=p[0],
                    p24=p[1],
                    anyHolm05=int(min(p) <= 0.025),
                )
            )
        if r % 20 == 0:
            print(r, flush=True)
    save("key_trials", out)
    for k in ["empty", "message"]:
        a = [t for t in out if t["kind"] == k]
        print(
            k,
            sum(t["anyHolm05"] for t in a),
            np.mean([t["adjacent"] for t in a]),
            np.mean([t["further"] for t in a]),
        )


if __name__ == "__main__":
    run()
