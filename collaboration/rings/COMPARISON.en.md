# Comparing three independent sets of ring annotations

**For raters** — use only [the masked cards and blank CSV](blind-kit.zip) until you have saved your scores. The comparison bundle contains ASTRA’s first pass.

## Input

Keep all 51 rows of form.csv, one per card, UTF-8. Use card coordinates (0–200, origin at the top left below the number). In hand, shoulder and mark cells enter x,y. In vertices enter consecutive x,y pairs separated by spaces or semicolons. Separate disconnected strokes with |. An example cell is `40,51 44,60 49,72 | 54,80 55,90`. Quote cells containing commas in comma-delimited CSV. Use NONE for explicitly no visible stroke and NA or blank for unscored. Retain uncertainty, gaps and crossings in the appropriate text columns. Do not join separated strokes. If using another notation, preserve the original file and document any conversion.

## Run after both CSV files are frozen

Unzip the [comparison bundle](ASTRA-rings-compare.zip). Keep blind-kit.zip inside it intact. Use Python 3.10+ in that folder. No third-party libraries or network access required.

```
python compare.py alex.csv bttp.csv --out comparison
python -m unittest -v test_compare
```

Choose a new output directory for each run. The script checks the SHA-256 of ASTRA’s original points. It excludes later open-review changes. The first pass was partially masked and used one AI assessor. Agreement cannot establish a reading.

## How to read the output

Open report.html locally. The Russian interface uses Кисть for hand, Концы for endpoints and Фрагменты for stroke counts. Toggle ASTRA, Alex and BTTP separately. Circles mark hands, squares mark endpoints. The numbers always describe all three. The report embeds notes from the CSVs. Keep the original inputs alongside hashes.json.

Each card counts once. Windows can overlap and the original scans differ in scale. All measurements use card pixels. In summary.csv, check eligible and excluded counts first. Then compare medians, nearest-rank 90th percentiles and counts within 5, 10 and 15 px, using n as denominator. These are descriptive tolerances. Ten pixels equal 5% of the card width.

- cards.csv contains 51 rows per group, for the trio and each pair. The hand, shoulder and mark columns give the largest pairwise distance within that group. Each pair uses all its available observations.
- ends requires one trace per participant in the group. We try both orientations relative to the first trace, minimizing the larger endpoint diameter and breaking ties by the sum of diameters. end1 and end2 follow the first trace. reversed flags flips of subsequent traces. Inspect the overlays to check whether everyone followed the same stroke.
- path_spread and chord_spread are ranges of polyline and straight-line lengths. reach_spread and gap_spread are ranges of shoulder–hand and hand–star centre distances. The latter includes the star radius.
- pieces lists stroke counts in group order. A question mark indicates missing data, including all untraced ASTRA cases. presence_disagreement means at least one explicit absence and one trace. none means unanimous explicit absence. unknown means incomplete data. multiple_review requires manual inspection. We do not pick a convenient fragment or infer crossings and contacts from free text.
