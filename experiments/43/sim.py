from blocks import *
import subprocess, sys


def run(tag, mode, n):
    rows = []
    for g, lines in enumerate(read(tag)):
        for l in lines:
            rows.append(
                str(g if mode == "full" else len(rows))
                + " "
                + l[0]["group"][2]
                + " "
                + " ".join(t["word"] for t in l)
            )
    out = subprocess.run(
        ["./sim", str(n)],
        input="\n".join(rows),
        capture_output=True,
        check=True,
        text=True,
    ).stdout
    rr = list(csv.DictReader(out.splitlines(), delimiter="\t"))
    result = []
    for m in "qd":
        a = [r for r in rr if r["mark"] == m]
        for col in [
            "overlap",
            "uniform",
            "gap",
            "mid",
            "midgap",
            "all",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "longK",
            "reg",
            "step6",
            "periodic",
            "period6",
        ]:
            b = float(a[0][col])
            null = np.array([float(r[col]) for r in a[1:]])
            result.append(
                dict(
                    tag=tag,
                    mode=mode,
                    mark=m,
                    metric=col,
                    n=int(a[0]["n"]),
                    pairs=a[0]["longPairs" if col.startswith("mid") else "pairs"],
                    actual=b,
                    random=np.mean(null),
                    lo=np.quantile(null, 0.025),
                    hi=np.quantile(null, 0.975),
                    p_high=(1 + sum(null >= b - 1e-10)) / (n + 1),
                    p_low=(1 + sum(null <= b + 1e-10)) / (n + 1),
                )
            )
    return result


if __name__ == "__main__":
    subprocess.run(["g++", "-O3", "-std=c++17", "sim.cpp", "-o", "sim"], check=True)
    ans = []
    for tag, mode, n in [
        ("ZL", "full", 1999),
        ("IT", "full", 999),
        ("ZL", "line", 999),
    ]:
        ans += run(tag, mode, n)
        save("permutation", ans)
        print(tag, mode, flush=True)
