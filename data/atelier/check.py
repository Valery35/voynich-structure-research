from pathlib import Path
import csv

def rows(name):
    with Path(__file__).with_name(name + ".tsv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))

b, s = rows("Bergamo"), rows("Savoy")
assert len(b) == 76 and len({row["media"] for row in b}) == 73
assert [r["folio"] for r in s] == [str(i) + side for i in range(1, 50) for side in "rv"][:-1]
main = [r for r in s if r["frame"] in ("в рамке", "открытое поле")]
assert main == s[7:] and len(main) == 90
assert [r["folio"] for r in s if r["frame"] == "вне основной серии"] == ["2v"]
frame = next(i for i, r in enumerate(s) if r["frame"] == "в рамке")
phase = next(i for i, r in enumerate(s) if r["phase_by_catalog"] == "II")
assert phase - frame == 3
print(len(b), len(s), len(main), s[frame]["folio"], s[phase]["folio"])
