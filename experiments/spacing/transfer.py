"""ASTRA-135. Run with Python 3.10+ and NumPy, passing the IVTFF directory."""
import csv
import hashlib
from pathlib import Path
import re
import sys
import numpy as np

FILES = {
    "ZL": ("ZL3b-n.txt", "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc"),
    "IT": ("IT2a-n.txt", "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5"),
}


def read(path, digest):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"Unexpected edition or line endings in {path}")
    result = {}
    hand = None
    for line in raw.decode().splitlines():
        if re.match(r"^<f\d+[rv]\d*>", line):
            meta = dict(re.findall(r"\$(\w)=(\S)", line))
            hand = meta.get("H", "") + meta.get("L", "")
            if hand not in ("1A", "2B", "3B") or not meta.get("B", "").isdigit():
                hand = None
                continue
            sheet = 100 * (ord(meta["Q"]) - 64) + int(meta["B"])
            last, end, known = -1, False, False
        m = re.match(r"^<(f\d+[rv]\d*)\.(\d+),.P0>\s*(.*)", line)
        if not hand or not m:
            continue
        page, number, s = m[1], int(m[2]), re.sub(r"<![^>]*>", "", m[3])
        if number != last + 1 or end:
            known = False
        known |= "<%>" in s
        end, last = "<$>" in s, number
        s = s.replace("<%>", "").replace("<$>", "").strip()
        if known and re.fullmatch("[a-z]+(?:[.,][a-z]+)*", s):
            s = s.replace("ch", "C").replace("sh", "H")
            result[page, number, re.sub("[.,]", "", s)] = hand[-1], sheet, s
    return result


def windows(lines, keys):
    rows = []
    for key in keys:
        side, sheet, s = lines[key]
        seq = key[-1]
        gaps = "".join({"": "0", ",": "1", ".": "2"}[x]
                       for x in re.findall("[a-zCH]([.,]?)", s))
        for i in range(2, len(seq) - 2):
            rows.append((side, sheet, seq[i-2:i] + seq[i+1:i+3], seq[i], gaps[i-2:i+2]))
    return map(np.asarray, zip(*rows))


def count(train, test):
    ref = np.sort(train)
    return np.searchsorted(ref, test, "right") - np.searchsorted(ref, test)


def trial(ctx, key, y, tr, te, size, reference):
    n = count(ctx[tr], ctx[te])
    te, n = te[n > 0], n[n > 0]
    c, k = ctx * size + y, key * size + y
    hits = count(c[tr], c[te])
    m = count(key[tr], key[te])
    correct = count(k[tr], k[te])
    p = (hits + .1) / (n + .1 * size)
    q = (correct + 3 * p) / (m + 3)
    # Sensitivity analysis keeping the original total evidence weight.
    adjusted = ((3 * hits + correct * n) / (3 + m) + .1) / (n + .1 * size)
    gain = np.log2(adjusted/p)
    if reference is None:
        return dict(zip(te, gain))
    same = np.mean([reference[i] for i in te])
    return len(te), (m > 0).sum(), np.log2(q/p).mean(), gain.mean(), same


def main(folder):
    data = {t: read(folder / f, h) for t, (f, h) in FILES.items()}
    keys = sorted(data["ZL"].keys() & data["IT"].keys())
    assert len(keys) == 1635
    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow("reading direction training runs matched refined bits adjusted full_same_targets p05_adj p95_adj".split())
    for tag, lines in data.items():
        side, sheet, context, target, gap = windows(lines, keys)
        _, ctx = np.unique(context, return_inverse=True)
        letters, y = np.unique(target, return_inverse=True)
        _, codes = np.unique(gap, return_inverse=True)
        key = ctx * 81 + codes
        for src, dst in (("A", "B"), ("B", "A")):
            tr, te = np.flatnonzero(side == src), np.flatnonzero(side == dst)
            assert not set(sheet[tr]) & set(sheet[te])
            assert sorted([len(tr), len(te)]) == [11797, 43339]
            rng = np.random.default_rng(136)
            ref = trial(ctx, key, y, tr, te, len(letters), None)
            for size, runs in [(len(tr), 1)] + ([(11797, 100)] if src == "B" else []):
                results = np.array([trial(ctx, key, y,
                                    tr if runs == 1 else rng.choice(tr, size, replace=False),
                                    te, len(letters), ref) for _ in range(runs)])
                values = [*results.mean(axis=0), *np.quantile(results[:, 3], [.05, .95])]
                output.writerow([tag, src+dst, size, runs, *(f"{v:.7g}" for v in values)])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
