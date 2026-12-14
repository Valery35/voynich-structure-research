from pathlib import Path
import numpy as np, pandas as pd, os, re, json
from functools import lru_cache
from collections import Counter, defaultdict
from scripts.prepare import prepare, digest

os.chdir(Path(__file__).resolve().parent)
Path("work").mkdir(exist_ok=True)
tags = ["ZL", "IT", "join"]
markers = ["aiin", "daiin", "chedy"]
labels = "qo ch sh o a d s y k l t p r other".split()


@lru_cache(None)
def signs(s):
    return tuple(re.findall("ch|sh|.", s))


@lru_cache(None)
def onset(s):
    if not s:
        return "-"
    return next((p for p in labels[:-1] if s.startswith(p)), "other")


def read(name):
    return pd.read_table(name + ".tsv", keep_default_na=False, low_memory=False)


def save(rows, name, cols=None):
    pd.DataFrame(rows, columns=cols).to_csv(
        name + ".tsv", sep="\t", float_format="%.10g", index=False
    )


def holm(p):
    p = np.asarray(p)
    o = p.argsort()
    return np.minimum(1, np.maximum.accumulate(p[o] * np.arange(len(p), 0, -1)))[
        np.argsort(o)
    ]


def data(tag):
    p = "work/tokens_" + tag
    path = Path(p + ".tsv")
    if not path.exists():
        prepare()
    assert (
        digest(path) == json.loads(Path("scripts/hashes.json").read_text())[path.name]
    )
    a = read(p)
    a["sheet"] = 100 * a.Q + a.B
    a["fold"] = a.sheet.map(read("folds").set_index("sheet").fold)
    assert a.fold.notna().all()
    a["first"] = a.line.eq(a.groupby("unit").line.transform("min"))
    a["run"] = (
        (a.word == "")
        | (a.word.shift() == "")
        | a[["page", "line", "seg"]].ne(a[["page", "line", "seg"]].shift()).any(axis=1)
        | a.pos.diff().ne(1)
    ).cumsum()
    a = a[a.word != ""].copy().reset_index(drop=True)
    a["start"] = a.groupby("run").pos.transform("min")
    a["end"] = a.groupby("run").pos.transform("max")
    a["loc"] = a.page + "." + a.line.astype(str) + "." + a.pos.astype(str)
    a["marker"] = a.word.isin(markers)
    assert a["loc"].is_unique
    return a
