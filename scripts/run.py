"""Reproduce the supplied tables in isolated work directories."""

from prepare import prepare, ROOT, work
import os, sys, subprocess, shutil

programs = {
    "31": "corpus experiment results",
    "41": "main paired boundary",
    "42": "predict",
    "43": "blocks sim compare",
    "44": "experiment generate more process factor keys validate decode",
}


def run(stage):
    target = work / stage
    target.mkdir(exist_ok=True)
    src = ROOT / "experiments" / stage
    for p in (
        list(src.glob("*.cpp"))
        + list(work.glob("tokens_*.tsv"))
        + list(work.glob("*.txt"))
    ):
        shutil.copyfile(p, target / p.name)
    for script in programs[stage].split():
        print("Stage", stage, script, flush=True)
        subprocess.run(
            [sys.executable, "-u", str(src / (script + ".py"))],
            cwd=target,
            check=True,
            stdout=subprocess.DEVNULL if script == "decode" else None,
        )
    for ref in sorted((ROOT / "results" / stage).glob("*.tsv")):
        out = target / ref.name
        if ref.read_text() != out.read_text():
            raise ValueError("Different results: " + str(out))
        print("Matched", ref.name, flush=True)


if __name__ == "__main__":
    os.environ.update(
        OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1"
    )
    selected = sys.argv[1:] or list(programs)
    if any(n not in programs for n in selected):
        raise SystemExit("Choose from " + str(list(programs)))
    prepare("44" in selected)
    for stage in selected:
        run(stage)
