from paired import *


def enc(s):
    return np.stack([s.eq(c) for c in plain], axis=1).astype(float)


def run():
    rows = []
    effects = []
    for tag in ["ZL", "IT", "join"]:
        for p in "dsyq":
            x = pool(tag, p)
            u = x[(x.L1 != "") & (x.R1 != "")]
            for ctrl in [
                "main",
                "exact",
                "noaiin",
                "middle",
                "unseen",
                "outA",
                "firm",
                "longleft",
                "3",
                "5",
            ]:
                if tag != "ZL" and ctrl not in ["main", "middle"]:
                    continue
                v = u
                if ctrl == "longleft":
                    v = u[u.L1.str.len() >= 3]
                if ctrl == "middle":
                    v = u[(u.pos >= 3) & (u.R1edge == 0)]
                a = v[v.subset == "train"]
                b = v[v.subset == "test"]
                if ctrl == "outA":
                    a = a[~a.base.str.startswith("a")]
                    b = b[b.base.str.startswith("a")]
                if ctrl in ("3", "5"):
                    b = b[b.hand == int(ctrl)]
                key = ctrl if ctrl in ("exact", "noaiin", "firm") else "main"
                b = sample(b, "L1", key)
                if len(b) < 2:
                    continue
                out = []
                for base in b.base.unique() if ctrl == "unseen" else [None]:
                    ta = sample(a[a.base != base] if base else a, "L1", key)
                    tb = sample(b[b.base == base], "L1") if base else b
                    if len(ta) < 2:
                        continue
                    s = tb.copy()
                    for side, j, name in [
                        ("L1", -1, "left"),
                        ("R1", 0, "right"),
                        ("L1", 0, "Lstart"),
                        ("R1", -1, "Rend"),
                    ]:
                        tx = enc(ta[side].str[j])
                        tz = enc(tb[side].str[j])
                        s[name], _ = compare(ta, tb, tx, tz)
                        if ctrl == "main" and tag == "ZL":
                            m = Matched(ta, Y=tx)
                            for c, f, h, r in zip(
                                plain, m.null, m.obs, m.diff / (tx.var(0) + 0.03)
                            ):
                                if f + h > 0:
                                    effects.append(
                                        dict(
                                            prefix=p,
                                            side=name,
                                            letter=c,
                                            plain=f,
                                            marked=h,
                                            score=r,
                                        )
                                    )
                    out.append(s)
                if not out:
                    continue
                z = sample(pd.concat(out), "L1")
                z["gap"] = z.left - z.right
                names = ["left", "right", "Lstart", "Rend", "gap"]
                m = Matched(z, Y=z[names])
                sim = m.permute(4999)
                m.summary(4999)
                for i, k in enumerate(names):
                    off = 0.5 if k != "gap" else 0
                    rows.append(
                        dict(
                            tag=tag,
                            prefix=p,
                            ctrl=ctrl,
                            rule=k,
                            n=len(z),
                            groups=len(m.n),
                            bases=z.base.nunique(),
                            sheets=len(m.bynames),
                            est=m.diff[i] + off,
                            low=m.lo[i] + off,
                            high=m.hi[i] + off,
                            p=(1 + sum(sim[:, i] >= m.diff[i] - 1.0e-10)) / 5000,
                            signP=m.signp[i],
                        )
                    )
        print(tag, flush=True)
    a = pd.DataFrame(rows)
    sel = (a.tag == "ZL") & (a.ctrl == "main") & (a.rule == "gap")
    a.loc[sel, "holm4"] = holm(a.loc[sel, "p"].values)
    save("boundary", a)
    save("boundary_train", effects)


if __name__ == "__main__":
    run()
