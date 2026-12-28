# ASTRA · Results of image measurements

[Русский](Results.ru.md) · [Original protocol](https://github.com/Valery35/voynich-structure-research/tree/9fa74a827d97e434238468aaeba67f761a212093/collaboration/blind-pilots)

ASTRA prepared the cards with source knowledge. These measurements describe the supplied crops. Reader judgments remain separate. This release contains no reader CSVs.

## R · Radial forms

[24 cards and source groups](R.key) · [Measurements](R-metrics.csv)

| Context | Cards | Dark fraction | Outer dark fraction | Radial variation |
|---|---:|---:|---:|---:|
| A · Astronomical | 8 | .1945 | .1150 | 1.469 |
| B · Botanical | 8 | .3635 | .2672 | .783 |
| Z · Zodiac | 8 | .1435 | .0985 | 1.288 |

All three zodiac medians lie closer to the astronomical medians. These descriptive comparisons cannot establish what the marks depict. The protocol’s reader impressions require actual ratings.

## I · Ink regions

[20 matched pairs](I.key) · [Measurements](I-metrics.csv)

| Measure | Flagged median | Comparison median | Flagged higher / tied / lower |
|---|---:|---:|---:|
| Thickness proxy (pixels) | 11.7938 | 10 | 12 / 1 / 7 |
| Dark fraction | .1064 | .1170 | 8 / 0 / 12 |
| Local contrast | 90.5 | 85 | 9 / 0 / 11 |

The thickness proxy uses the largest inscribed diameter in a thresholded mask. A thicker region alone cannot establish retracing or a correction. The locus in each key pair identifies the flagged location. Use the individual boxes to locate each crop.

## Reproduction

Each key starts with its salt followed by one JSON row per card. Hash the entire original file including line endings and compare with the commitment in the corresponding HTML. Both keys and all five files listed in the protocol matched their SHA-256 commitments. Run [measure.py](measure.py) in a working copy with both HTML files, Python, NumPy and OpenCV. Both regenerated CSVs matched byte for byte. Run [check.py](check.py) alongside the keys for the group summaries. [compare.py](compare.py) is for separate reader exports.
