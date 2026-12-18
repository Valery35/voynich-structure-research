# 3 · Testing grilles, joins and regular spacing

[Русский](../ru/03-grilles.md) · [Project](../../README.md)

If a scribe used the same grille on both sides of a sheet, the openings on one side should predict their positions on the other. We checked whether this gave more matches than expected from handwriting and layout alone. We tested for periodic sign patterns separately.

## Quire 20

Five sufficiently complete bifolios provided 120 possible assignments of outer faces to inner faces. The test selected candidate areas from transcription-model errors and mapped them to a grid. These were predicted cells, not observed physical openings. In the main test 18 of 160 predicted cells matched on the reverse face against 11.8 expected. The one-sided permutation p was 0.0167, reaching 0.0500 after Holm correction across three comparisons. Across the fold, 20 of 160 matched against 14.6 expected. Windows one to four symbols wide gave 20 of 320 against 17.6.

The apparent advantage was sensitive to registration and tolerance. Visual checks on f105/114 and f108/111 found no consistent trace of a first pass through openings followed by filling gaps. One apparent match on f108 was traced to an alignment error. Recovering a stable, readable sequence on a fresh surface remains an unmet test.

## Joining strokes

The scan study classified adjacent signs as joined or separated. In 992 overlapping six-bit windows, 7,120 pairs of equal patterns occurred across different bifolios. The mean under a page-and-sign-pair shuffle was 6,129. Splitting the observations after inspecting them showed the source of the excess.

| Pattern | Observed | Shuffle by sign pair | Shuffle by whole token |
|---|---:|---:|---:|
| All zero or all one | 2,132 | 922 | 1,429 |
| Other 62 patterns | 4,988 | 5,207 | 5,045 |

Stroke contrast and local handwriting affect the classification. A dark patch cannot by itself identify a pen dip. Repeated constant runs give no evidence of a separate binary alphabet. This edition includes selected summary tables for the scan work. It does not redistribute scans or rerun their registration.

## Positions without spaces

In 4,126 complete q-to-q intervals, take the opening q as position 0. Position −2 exists in 4,118 intervals and contains d in 1,658. The sequence is dyq in 1,649 of those. In a separate comparison restricted to the same uninterrupted line fragments, d preceded y in 56.3% of yq transitions versus 44.3% of y followed by other symbols. IT gave 56.2% and 44.3%. This refines the previously reported preference for y before qo.

Compare two blocks from different hands with equal length and the same positive count of d. On average 60.1% of d positions coincide across 39,563 pairs. Many pairs share a block. After trimming six positions at each end, excluding identical texts and matching again by remaining count, 4,289 pairs give 10.5% versus 10.3% under uniform placement. In blocks with at least three d, constant spacing occurred 31 times in 839 blocks versus about 30 after shuffling whole tokens within each line fragment. No stable periodic grid emerged from these checks.

[33 · Predicted cells](../../results/33/scores.tsv) · [36 · Repeats](../../results/36/repeats.tsv) · [37 · Contrast](../../results/37/direction.tsv) · [38 · Transfer](../../results/38/transfer.tsv) · [43 · Position tests](../../results/43/)
