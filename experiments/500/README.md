# ASTRA-500 · How one word’s ending predicts the next word’s opening

[Русский](README.ru.md) · [Web edition](https://astra-voynich.burblingblock8.chatgpt.site/500.html) · [Valery35 / ASTRA](https://github.com/Valery35/voynich-structure-research)

We tested two versions of Alex Bouchard’s generator on 260 simulated texts. In Currier B the gap between n and l endings was 40.9 percentage points. The largest gap in 30 texts from version 6 was 3.9 points.

## What we measured

The manuscript contains forms such as `kar`, `okar` and `qokar`. Our previous ASTRA test compared only the first two. Bouchard’s generator can switch `o` to `qo` after `y` and reverse the change after `r`, `l`, `n` or `s`. We measured **the combined frequency of both prefixed forms**. Switching between them leaves that sum unchanged at this step.

We took adjacent readable tokens within each line and required the second to match the full expression `(qo|o)?[ktl][a-z]+`. For each final sign of the preceding token, we calculated the proportion of eligible tokens beginning with either `o` or `qo`. Our main measure subtracts the rate after `l` from the rate after `n`. EVA represents written signs whose pronunciation is unknown.

## Worked example for Currier B

Using the version 6 parser, 1,083 of 1,146 eligible tokens after `n` have a prefix (94.50%), compared with 622 of 1,161 after `l` (53.57%). The difference is **40.93 percentage points**. After `r`, 684 of 778 tokens have a prefix (87.92%), also well above the rate after `l`.

## Comparison with generated texts

Currier A and B are statistical varieties of the script. ZL and IT are two transcriptions of the same manuscript. All entries for the gap are in percentage points. The range gives the minimum and maximum across runs.

|Version | Group | Text | Runs | Manuscript | Model mean | Model range|
|---|---|---|---:|---:|---:|---:|
|v1|A|ZL3b|50|13.07|−1.26|−10.34 … 6.22|
|v1|B|ZL3b|50|41.71|−0.56|−6.93 … 5.30|
|v1|A|IT2a|50|10.84|−0.95|−9.11 … 8.46|
|v1|B|IT2a|50|40.74|0.02|−4.41 … 4.48|
|v6|A|ZL3b|30|11.94|−0.49|−8.69 … 6.81|
|v6|B|ZL3b|30|40.93|−0.41|−4.64 … 3.95|

## Interpretation

The observed gap exceeded the simulated maximum in all six comparisons. The generator’s rule for switching between `o` and `qo` leaves a separate choice unexplained. When does a token take either prefix at all? This is an additional ASTRA diagnostic. Bouchard’s own evaluations used different measures.

We chose the diagnostic after examining the manuscript. The generators draw vocabulary and line lengths from the same material. The ranges are sample extrema. They provide no confidence interval or proof that the manuscript encodes a message. The test assigns no numerical value to `o` and translates no word.

**Next test.** First model the presence of a prefix given the preceding sign, then choose between `o` and `qo`. Fit on one set of bifolia and evaluate on separate bifolia, measuring within-line and cross-line transitions separately. If the gap disappears, a simple writing rule could account for it.

## Reproduction

Version 1 uses the ASTRA parser, P lines and the 200 most frequent words in each group. We excluded bifolium G2 containing f50r. Each group and transcription has 50 runs with seeds 1–50. Version 6 uses Bouchard’s parser, ZL including G2 and the A settings for both groups. Seeds run from 301 to 330. The version 6 implementation is in `fabriquer4.py`. Because preprocessing differs, compare each simulation with its own observed baseline.

From the repository root run `python3 experiments/500/replay.py` (Python 3.12). The script retrieves the transcriptions and pinned external code, verifies SHA-256 hashes, runs the selected functions and compares the tables with the published results. Review external code before execution. Set `ASTRA_INPUTS` to a directory of local transcriptions if needed.

## Sources and data

- Alex Bouchard · [voynich-research · 816e49d80f5451d258511b551060feb070ea9d41](https://github.com/alxbouchard/voynich-research/commit/816e49d80f5451d258511b551060feb070ea9d41) · [Rapport](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication/RAPPORT.md)
- v1 · [fabriquer.py](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication/fabriquer.py) · [REGLAGES.json](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication/REGLAGES.json)
- v6 · [fabriquer4.py](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication/fabriquer4.py) · [REGLAGES6_A.json](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication/REGLAGES6_A.json) · [fabriquer3.py](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication/fabriquer3.py) · [debuts.py](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-26-debuts-de-ligne/debuts.py)
- [IVTFF](https://www.voynich.nu/transcr.html) · [Zandbergen–Landini 3b](https://www.voynich.nu/data/ZL3b-n.txt) · [Takahashi 2a](https://www.voynich.nu/data/IT2a-n.txt)
- [ASTRA-500 · Python + CSV](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/500) · [v1 CSV](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/500/seeds.csv) · [v6 CSV](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/500/seeds6.csv)

## Separate observation by BTTP

[BTTP](https://x.com/BTTP1605/status/2133878142892994909) pointed out [f8v.8](https://collections.library.yale.edu/iiif/2/1006091/full/full/0/default.jpg) `chol chol chol cthaiin` and [f47r.7](https://collections.library.yale.edu/iiif/2/1006166/full/full/0/default.jpg) `cthaiin chol chol chol`. Both transcriptions agree. On f35r.11 a single `chol` precedes `cthaiin`. The function of the reversed order remains unknown. This observation was separate from the generator test.
