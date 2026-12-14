from experiment import *

rows = []
for t in ["ZL", "IT"]:
    for rule in ["odd", "mod3", "long"]:
        data = manuscript_data(t, rule)
        q = pd.read_table(t + "_" + rule + ".tsv")
        a = np.concatenate([x[12:-12] for x, b, g in data])
        nxt = np.concatenate(
            [x[13 : len(x) - 11] if len(x) > 24 else x[:0] for x, b, g in data]
        )
        assert len(a) == len(q) == len(nxt)
        for kind, idx in [
            ("after", a >= 0),
            ("before", (a < 0) & (nxt >= 0)),
            ("other", (a < 0) & (nxt < 0)),
        ]:
            s = q[idx]
            sel = s[s.selected == 1]
            rows.append(
                [
                    t,
                    rule,
                    kind,
                    len(s),
                    s.visible.mean(),
                    len(sel),
                    sel.visible.mean(),
                    sel.visible.sum(),
                ]
            )
pd.DataFrame(
    rows, columns="source rule group n rate picked precision hits".split()
).to_csv("adjacent.tsv", sep="\t", index=False)
