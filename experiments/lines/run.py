"""Recompute the aggregate release tables. Keep transcriptions and token-level outputs under work/."""

import itertools, os, subprocess, sys, hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parents[1]
env = dict(
    os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1"
)
work = repo / "work" / "lines"
work.mkdir(exist_ok=True, parents=True)


def run(path):
    print("Running", path.name, flush=True)
    subprocess.run([sys.executable, str(path)], check=True, cwd=work, env=env)


run(repo / "scripts" / "prepare.py")
run(here / "sample.py")
for name, sha in [
    ("lines", "9719423dbd04ee562688fed48634b399b22783e460a6dcda53e27eb7bcf025df"),
    ("pages", "2dc7583d659a03abbaf99fbd770bf80b779527ab406fdc11469933ef5f7535d7"),
]:
    if hashlib.sha256((work / (name + ".tsv")).read_bytes()).hexdigest() != sha:
        raise ValueError(name)
for name in ["counters", "forecast", "modes", "lag", "joint"]:
    run(here / (name + ".py"))
for path in sorted((repo / "results/lines").glob("*.tsv")):
    with path.open() as a, (work / path.name).open() as b:
        for i, (ref, new) in enumerate(itertools.zip_longest(a, b), 1):
            if ref == new:
                continue
            if ref is None or new is None:
                raise ValueError((path.name, i))
            for x, y in zip(
                ref.strip().split("\t"), new.strip().split("\t"), strict=True
            ):
                if x != y and not abs(float(x) - float(y)) <= 1e-10:
                    raise ValueError((path.name, i, x, y))
    print("Verified", path.name)
