from common import *

fold = folds()
plain = "abcdefghijklmnopqrstuvwxyz"
units = list(plain) + ["ch", "sh", "ckh", "cth", "cfh", "cph"]


def prepare(v):
    A = load("ZL" if v == "glyph" else v)
    K = 32 if v == "glyph" else 26

    def encode(a):
        t = a["st"]
        parts = re.findall("c[ktfp]h|ch|sh|.", t) if v == "glyph" else list(t)
        seq = np.array([units.index(s) for s in parts], np.int32)
        gaps = {k: b for k, b in zip(a["cuts"], a["bd"])}
        u = np.array(
            [gaps.get(k, "") for k in np.r_[0, np.cumsum(list(map(len, parts)))[:-1]]]
        )
        return seq, u

    A = [a for a in A if a["st"]]
    data = [encode(a) for a in A]
    y = np.concatenate([a for a, b in data])
    b = np.concatenate([b for a, b in data])
    lengths = np.array([len(a) for a, b in data])
    off = np.r_[0, np.cumsum(lengths)]
    ix = np.repeat(np.arange(len(A)), lengths)
    p = np.arange(len(y)) - off[ix]
    r = lengths[ix] - 1 - p
    d = dict(y=y, cut=b != "", weak=b == ",", ix=ix, off=off, p=p, r=r, K=K, v=v)
    meta = pd.DataFrame(
        [
            dict(
                i=i,
                fold=fold[a["s"]],
                s=a["s"],
                page=a["page"],
                line=a["line"],
                pos=a["pos"],
                g=a["g"],
                L=a["L"],
                hand=a["hand"],
                H=a["H"],
                text=a["st"],
                raw=" ".join(a["w"]),
                N=lengths[i],
            )
            for i, a in enumerate(A)
        ]
    )
    for k in ["fold", "s", "L", "hand", "H", "g"]:
        d[k] = meta[k].values[ix]
    for dirn, sign in [("left", -1), ("right", 1)]:
        codes = np.zeros(len(y), np.int64)
        h = []
        for j in range(1, 8):
            if sign < 0:
                valid = p >= j
                offset = j
            else:
                valid = r >= j - 1
                offset = 1 - j
            codes += np.where(
                valid, (np.roll(y, offset).astype(np.int64) + 1) * 33 ** (j - 1), 0
            )
            u, ids = np.unique(np.where(valid, codes, 0), return_inverse=True)
            h.append((u, ids.astype(np.int32)))
        d[dirn] = h
    save("fragments_" + v, meta)
    import pickle

    with open("cache/" + v + ".bin", "wb") as f:
        pickle.dump(d, f, protocol=5)
    print(v, len(A), len(y), sum(d["cut"]), sum(d["weak"]), flush=True)


def get(v):
    import pickle

    with open("cache/" + v + ".bin", "rb") as f:
        return pickle.load(f)


def decode(z):
    s = []
    while z:
        s.append(units[z % 33 - 1])
        z //= 33
    return s[::-1]


if __name__ == "__main__":
    import multiprocessing as mp

    Path("cache").mkdir(exist_ok=True)
    with mp.Pool(4) as pool:
        pool.map(prepare, V + ["glyph"])
