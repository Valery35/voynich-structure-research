# ASTRA · Fifth interim report

> Update for 1.0. The map retains the plan. The release archive includes [completed audit 132](../archive/S132.txt).

[Русский](../ru/memory.md) · [Maps and instructions](../../memory/README.md) · [Catalog in Russian](../../memory/catalog.md) · [Previous report](spacing.md)

> No medieval scribe was interrogated and executed in the course of this study.
>
> We are therefore unable to verify our findings by the methods customary in the period under review.
>
> — [From the short story “It Wasn’t in the Contract”](../../stories/contract.md)

**Within lines, the final sign of a token helps predict the next onset in all three groups. Across line breaks the evidence is weak.** The full preceding token adds a small, model-sensitive gain beyond its ending. These results leave encryption, copying and rule-based generation open.

## Research map

ASTRA Memory v2 contains 201 nodes and 774 links. The 135 stage IDs cover 134 documented stages and a plan for audit 132 with no completed result located. There are 20 ASTRA hypotheses, seven syntheses, 19 external sources and 20 claims drawn from them. ASTRA proposes [30 comparisons](../../memory/data/rivals.txt). Sources include preprints, software, a forum discussion and proposed experiments. Some were reviewed through abstracts only.

[The seven syntheses](../../memory/report.md) cover cross-line memory, physical gap width, A/B transfer, controls for repetition, illustration effects, bifolium geometry and the history of q when testing d. [External claims X01–X20](../../memory/external.md) connect those questions to other studies. B01 and X04 are new exploratory analyses. Stage IDs are unchanged.

## X04 · Does the rest of the token help?

Inspired by [Antuña Díaz](https://doi.org/10.5281/zenodo.25162759), we predicted the first sign of the next token within a line. The source study uses a different prediction target. We matched 1,635 P0 lines with identical unspaced sign streams in ZL and IT. Token boundaries may differ. Each prediction excluded the entire target bifolium from training, across 45 bifolia.

| Group | Last sign over hand and position, ZL / IT | Full form over three final signs, ZL / IT |
|---|---:|---:|
| 1A | +0.064 / +0.080 | −0.00015 / −0.00058 |
| 2B | +0.177 / +0.201 | +0.00320 / +0.00360 |
| 3B | +0.153 / +0.180 | +0.00291 / +0.00363 |
| Pooled | +0.141 / +0.164 | +0.00230 / +0.00266 |

Values are mean log₂ predictive gains per boundary at smoothing weight 100. We treated ch and sh as single units and joined uncertain spaces. The baseline uses hand and A/B group, paragraph onset, and whether the pair touches either line edge. Successive predictors add one, two and three final signs, then the whole form for tokens longer than three signs.

Of 10,733 ZL and 11,485 IT boundaries, 4,721 and 4,972 allowed exchanges under the strict control. We shuffled preceding forms within bifolium, hand, position flags, token length and three-sign ending. The 999 permutations gave one-sided p = 0.007 and 0.006 for the pooled full-form increment. We selected this setting after inspecting gains. At weight 20 the increment falls to about −0.010 bits in each reading. Excluding identical adjacent tokens at weight 100 leaves +0.00249 / +0.00276 bits. Near copies remain.

The 95% intervals from 1,999 bifolium resamples with fixed predictions include zero for the full-form gain in 1A and 2B. The interval for 3B is positive at weight 100, with only seven bifolia. We have no direct evidence of a difference between hands. Both readings represent the same manuscript. These exploratory tests have no multiple-testing correction.

## B01 · What survives a line break?

We compared 452 neighboring pairs of paragraph-interior lines in 143 runs on 72 pages using 1,999 permutations. Shuffling within continuous runs of the same paragraph gave p = 0.0925 / 0.124 for associations between signs across the break. This mutual information measure and the predictive gains in X04 have different baselines.

After dropping edge tokens, we compared proportions of forms with initial q, any d, ee and ii. Mean squared differences between neighbors were 14.6% / 16.2% below the page shuffle baseline. Against the within-run baseline, the reduction was 2.9% / 2.9% (p = 0.109 / 0.120). For 282 pairs in 2B it was 7.4% / 7.7%. Removing shared forms reduced it to 5.7% / 4.7% (p = 0.0335 / 0.078). This does not establish a general reset rule.

## Three comparisons to pursue

- **Copying and segmentation.** [Timm](https://arxiv.org/abs/1407.6639) and [Rozanova and Temerev](https://arxiv.org/abs/2608.17096) motivate repeating X04 at agreed boundaries while excluding recent one-edit neighbors. Tune smoothing on inner training folds.
- **Reset and page history.** Compare the first three transitions after a wrap under a [reset cipher](https://doi.org/10.5281/zenodo.25113611) and a generator with [line memory](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1752).
- **Grilles and information loss.** [Zandbergen’s fragment table](https://arxiv.org/abs/2104.12548) can sit apart from the parchment. Compare free selection and known plaintext encoding on the same table using edit positions and recoverability.

[Reproduction](../../memory/README.md) · [Boundary estimates](../../memory/data/juncture.tsv) · [Permutations](../../memory/data/null.tsv) · [Line pairs](../../memory/data/bridge.tsv)
