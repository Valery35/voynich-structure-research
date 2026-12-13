import numpy as np, pandas as pd, collections as co
from functools import lru_cache
from pathlib import Path
from scipy.stats import rankdata


def read(n):
    return pd.read_table(n + ".tsv", keep_default_na=False)


def save(n, x):
    pd.DataFrame(x).to_csv(n + ".tsv", sep="\t", index=False, float_format="%.9g")


def holm(p):
    r = np.argsort(p)
    u = np.zeros(len(r))
    u[r] = np.minimum(
        1, np.maximum.accumulate(np.array(p)[r] * np.arange(len(r), 0, -1))
    )
    return u


on = ["qo", "sh", "ch", "o", "d", "y", "_"]
en = ["eody", "edy", "iin", "ey", "y", "ol", "ar", "or", "l", "r", "_"]
names = ["start_" + k for k in on] + ["end_" + k for k in en] + ["length"]


def onset(w):
    return next((k for k in on[:-1] if w.startswith(k)), "_")


def tail(w):
    return next((k for k in en[:-1] if w.endswith(k)), "_")


@lru_cache(None)
def feats(w):
    a = np.zeros(len(names))
    a[on.index(onset(w))] = a[len(on) + en.index(tail(w))] = 1
    a[-1] = min(10, len(w))
    return a


@lru_cache(None)
def corpus(tag):
    t = read("tokens_" + tag)
    t["first"] = t.pos.eq(1).astype(int)
    t["last"] = (t.pos == t.groupby(["page", "line"]).pos.transform("max")).astype(int)
    t["opening"] = (t.line == t.groupby("unit").line.transform("min")).astype(int)
    t["sheet"] = 100 * t.Q + t.B
    t["hand"] = t.group.str[2].astype(int)
    t["lang"] = t.group.str[1]
    t["slot"] = np.select([t.pos == 1, t.pos <= 3, t.pos <= 6], [1, 2, 3], 4)
    t["subset"] = np.select(
        [(t.hand <= 2) & (t.Q != 20), t.hand.isin([3, 5])], ["train", "test"], "extra"
    )
    assert not set(t.sheet[t.subset == "train"]) & set(t.sheet[t.subset == "test"])
    for delta in [-3, -2, -1, 1, 2, 3]:
        k = ("L" if delta < 0 else "R") + str(abs(delta))
        z = t.shift(-delta)
        good = (
            t.page.eq(z.page)
            & t.line.eq(z.line)
            & t.seg.eq(z.seg)
            & (z.pos == t.pos + delta)
        )
        for j in range(1, abs(delta) + 1):
            good &= t.word.shift(-j * np.sign(delta)).ne("")
        t[k] = z.word.where(good, "")
        if abs(delta) == 1:
            t[k + "edge"] = (
                z["last" if delta == 1 else "first"].where(good, -1).astype(int)
            )
    t["firm"] = t.bound.ne(",") & ~(
        t.bound.shift(-1).eq(",") & t.line.eq(t.line.shift(-1))
    )
    return t[t.word != ""].copy()


@lru_cache(None)
def pool(tag, p):
    t = corpus(tag)
    allw = set(t.word)
    bases = {s[1:] for s in allw if s.startswith(p) and s[1:] in allw}
    v = []
    for mark, offset in [(0, ""), (1, p)]:
        a = t[t.word.isin([offset + s for s in bases])].copy()
        a["base"] = a.word.str[mark:]
        a["mark"] = mark
        a["prefix"] = p
        v.append(a)
    u = pd.concat(v, ignore_index=True)
    assert not u.duplicated(["base", "index"]).any()
    return u


def sample(t, side, ctrl="main"):
    keys = ["page", "base", "opening"]
    if side not in ["first", "last"]:
        t = t[t[side] != ""]
        keys.append("pos" if ctrl == "exact" else "slot")
        if ctrl == "edge":
            keys.append(side[:1] + "1edge")
        if ctrl == "noecho":
            t = t[~t[side].eq(t.base) & ~t[side].eq(t.prefix + t.base)]
        if ctrl == "other":
            other = "L1" if side == "R1" else "R1"
            t = t.assign(other=t[other].map(tail if other == "L1" else onset))
            keys += ["other"]
    if ctrl == "noaiin":
        t = t[t.base.ne("aiin")]
    if ctrl == "noa":
        t = t[~t.base.str.startswith("a")]
    if ctrl == "long":
        t = t[t.base.str.len() > 1]
    if ctrl == "firm":
        t = t[t.firm]
    if ctrl == "body":
        t = t[t.opening == 0]
    if ctrl == "paragraph":
        t = t[t.opening == 1]
    if ctrl == "inner":
        t = t[t.pos > 1]
    if ctrl == "core":
        t = t[~t.base.str.startswith(tuple("dsyq"))]
    if ctrl in ["A", "B"]:
        t = t[t.lang == ctrl]
    if ctrl in ["test", "train"]:
        t = t[t.subset == ctrl]
    if ctrl.isdigit():
        t = t[t.hand == int(ctrl)]
    h = t[t.groupby(keys).mark.transform("nunique") > 1].copy().reset_index(drop=True)
    h["grp"] = h.groupby(keys).ngroup()
    return h.sort_values(["grp", "mark"], kind="stable").reset_index(drop=True)


class Matched:
    def __init__(self, t, side=None, Y=None):
        self.t = t
        self.X = (
            np.array(Y, dtype=float)
            if Y is not None
            else (
                t[[side]].to_numpy(dtype=float)
                if side in ["first", "last"]
                else np.stack([feats(w) for w in t[side]])
            )
        )
        if self.X.ndim == 1:
            self.X = self.X[:, None]
        g = self.g = t.grp.to_numpy()
        a = self.a = t.mark.to_numpy()
        n = np.bincount(g)
        self.n = n
        self.k = np.bincount(g, weights=a).astype(int)
        self.starts = np.r_[0, n.cumsum()[:-1]]
        self.prop = self.k[g] / n[g]
        self.weight = self.k * (n - self.k) / n
        self.W = self.weight.sum()
        self.obs = self.avg(a)
        self.null = self.avg(1 - a)
        self.diff = self.obs - self.null
        self.strata = np.add.reduceat(
            (a - self.prop)[:, None] * self.X, self.starts, axis=0
        )
        V = self.X - np.add.reduceat(self.X, self.starts, axis=0)[g] / n[g, None]
        self.sd = (
            np.sqrt((self.prop * (1 - self.prop) * n[g] / (n[g] - 1)) @ (V**2)) / self.W
        )
        self.ok = self.sd > 1e-10
        self.z = self.diff / np.where(self.ok, self.sd, 1)
        self.units = t.iloc[self.starts]

    def avg(self, a):
        return (
            (a * (1 - self.prop if np.array_equal(a, self.a) else self.prop))
            @ self.X
            / self.W
        )

    def permute(self, R=4999):
        rand = np.random.default_rng(41315)
        # Uniformly assign k marked forms to the n sites of each stratum.
        out = np.zeros((R, self.X.shape[1]))
        V = (
            self.X
            - np.add.reduceat(self.X, self.starts, axis=0)[self.g]
            / self.n[self.g, None]
        )
        for n in np.unique(self.n):
            for k in np.unique(self.k[self.n == n]):
                idx = self.starts[(self.n == n) & (self.k == k)]
                m = len(idx)
                b = min(k, n - k)
                for left in range(0, R, 400):
                    u = out[left : left + 400]
                    size = len(u)
                    if b == 1:
                        ids = idx + rand.integers(0, n, (size, m))
                    else:
                        ids = (
                            idx[None, :, None]
                            + rand.random((size, m, n), dtype="f").argsort(2)[:, :, :b]
                        ).reshape(size, -1)
                    u += V[ids].sum(1) * (1 if k == b else -1)
        return out / self.W

    def summary(self, R=4999):
        sim = self.permute(R)
        self.fp = (1 + (abs(sim) >= abs(self.diff) - 1e-10).sum(0)) / (R + 1)
        self.cp = (
            1
            + (
                abs(sim / np.where(self.ok, self.sd, 1)).max(1)[:, None]
                >= abs(self.z) - 1e-10
            ).sum(0)
        ) / (R + 1)
        ref = ((sim[:, self.ok] / self.sd[self.ok]) ** 2).sum(1)
        actual = (self.z[self.ok] ** 2).sum()
        rng = np.random.default_rng(981)
        sh, idx = np.unique(self.units.sheet, return_inverse=True)
        c = np.zeros((len(sh), self.X.shape[1]))
        np.add.at(c, idx, self.strata)
        signs = rng.choice([-1, 1], (R, len(sh)))
        alt = (((signs @ c[:, self.ok]) / self.W / self.sd[self.ok]) ** 2).sum(1)
        self.signp = (
            1 + (abs(signs @ c / self.W) >= abs(self.diff) - 1e-10).sum(0)
        ) / (R + 1)
        self.positive = (c > 1e-9).sum(0)
        self.negative = (c < -1e-9).sum(0)
        self.bynames = sh
        self.by = c
        wt = np.bincount(idx, weights=self.weight)
        b = rng.multinomial(len(sh), np.ones(len(sh)) / len(sh), 5000)
        self.lo, self.hi = np.quantile(
            (b @ c) / (b @ wt)[:, None], [0.025, 0.975], axis=0
        )
        return dict(
            n0=sum(self.a == 0),
            n1=sum(self.a == 1),
            bases=self.t.base.nunique(),
            pages=self.t.page.nunique(),
            sheets=len(sh),
            groups=len(self.n),
            weight=self.W,
            T=actual,
            p=(1 + (ref >= actual - 1e-9).sum()) / (R + 1),
            signP=(1 + (alt >= actual - 1e-9).sum()) / (R + 1),
        )
