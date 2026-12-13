from base import *


def run():
    rows = []
    features = []
    catalog = []
    sheets = []
    for tag in ["ZL", "IT", "join"]:
        for p in "dsyq":
            x = pool(tag, p)
            summary = (
                x.groupby(["base", "mark"])
                .agg(
                    n=("word", "size"),
                    starts=("first", "sum"),
                    ends=("last", "sum"),
                    pages=("page", "nunique"),
                )
                .unstack()
            )
            summary.columns = [a + str(b) for a, b in summary.columns]
            summary["form"] = p + summary.index
            summary["prefix"] = p
            summary["tag"] = tag
            for side in ["first", "last", "L1", "R1", "L2", "R2", "L3", "R3"]:
                u = sample(x, side)
                m = Matched(u, side)
                v = m.summary(4999 if side in ["first", "R1", "L1"] else 1999)
                key = dict(tag=tag, prefix=p, side=side)
                rows.append({**key, **v})
                ns = names if side not in ["first", "last"] else [side]
                for j, k in enumerate(ns):
                    features.append(
                        dict(
                            **key,
                            feature=k,
                            plain=m.null[j],
                            marked=m.obs[j],
                            delta=m.diff[j],
                            low=m.lo[j],
                            high=m.hi[j],
                            z=m.z[j],
                            p=m.fp[j],
                            within=m.cp[j],
                            signP=m.signp[j],
                            plus=m.positive[j],
                            minus=m.negative[j]
                        )
                    )
                if side == "first":
                    a = (
                        pd.DataFrame(
                            dict(base=m.units.base.values, w=m.weight, v=m.strata[:, 0])
                        )
                        .groupby("base")
                        .sum()
                    )
                    for i in [0, 1]:
                        b = u[u.mark == i].groupby("base")["first"].agg(["sum", "size"])
                        summary["localN" + str(i)] = b["size"].reindex(
                            summary.index, fill_value=0
                        )
                        summary["localStart" + str(i)] = b["sum"].reindex(
                            summary.index, fill_value=0
                        )
                    summary["weight"] = a.w
                    summary["diff"] = a.v / a.w
                    for i, s in enumerate(m.bynames):
                        j = m.units.sheet.values == s
                        sheets.append(
                            dict(
                                **key,
                                sheet=s,
                                diff=m.by[i, 0] / m.weight[j].sum(),
                                weight=m.weight[j].sum()
                            )
                        )
            catalog.append(summary.reset_index())
            print(tag, p, flush=True)
    a = pd.DataFrame(rows)
    for tag in ["ZL", "IT", "join"]:
        q = (a.tag == tag) & a.side.isin(["first", "L1", "R1"])
        a.loc[q, "holm"] = holm(a.loc[q, "p"].values)
    save("tests", a)
    save("features", features)
    save("catalog", pd.concat(catalog))
    save("sheets", sheets)


if __name__ == "__main__":
    run()
