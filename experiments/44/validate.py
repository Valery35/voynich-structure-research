from generate import *
from more import recount


def run():
    d = read()
    z = list(csv.DictReader(open("generated.tsv"), delimiter="\t"))
    rows = []
    for meth in ["w", "random", "echo", "table", "message"]:
        x = [r[meth] for r in z]
        verify(d, x)
        for n, (val, _, nn, _) in enumerate(recount(d, x)):
            file = "scores.tsv" if meth == "w" else "synthetic_scores.tsv"
            row = next(
                t
                for t in csv.DictReader(open(file), delimiter="\t")
                if t["name"] == ("ZL" if meth == "w" else meth)
                and t["mode"] == "edge"
                and t["lag"] == ["1", "2-4"][n]
                and t["metric"] == "order"
            )
            assert abs(val - float(row["obs"])) < 1e-10
        print(meth, "verified", flush=True)
    for meth in ["random", "table", "echo"]:
        for j in range(25):
            x = synth(d, meth, 44300 + j)
            verify(d, x)
            tab = recount(d, x)
            rows.append(dict(method=meth, seed=44300 + j, adj=tab[0][0], far=tab[1][0]))
        print(
            meth,
            np.mean([t["adj"] for t in rows if t["method"] == meth]),
            np.mean([t["far"] for t in rows if t["method"] == meth]),
            flush=True,
        )
    save("seeds", rows)


if __name__ == "__main__":
    run()
