import os, csv
from pathlib import Path
from statistics import mean

os.chdir(Path(__file__).resolve().parent)
with open("slopes.tsv", "w", newline="") as h:
    out = csv.writer(h, delimiter="\t", lineterminator="\n")
    out.writerow("setting book tokens types slope_10_200".split())
    for s in ["zipf6", "zipf502"]:
        L = []
        for r in csv.DictReader(open(s + ".tsv"), delimiter="\t"):
            if r["rank"] != "1":
                continue
            out.writerow([s, r["book"], r["tokens"], r["types"], r["slope_10_200"]])
            if r["book"].isdigit():
                L.append(float(r["slope_10_200"]))
            else:
                print(s, r["book"], r["slope_10_200"])
        print(s, len(L), mean(L), min(L), max(L))
