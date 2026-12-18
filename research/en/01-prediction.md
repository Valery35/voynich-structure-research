# 1 · Can we recover missing spaces?

[Русский](../ru/01-prediction.md) · [Project](../../README.md) · [Stage 31 code](../../experiments/31/)

A **token** is a sequence between spaces in the transcription. We use EVA to represent the signs in Latin letters. For example, `ch` may stand for a single handwritten sign. Recovering a space establishes agreement with a transcriber. Whether that space divides words is a separate question.

## One step at a time

We used 170,106 EVA characters in 4,924 uninterrupted fragments from 205 pages of the ZL paragraph corpus. We removed spaces, reset context at each break and tested on ten folds. Both leaves and both sides of each bifolio stayed together. For each of 165,182 predictions the model had access to the true preceding characters only. The result measures single-step prediction.

| Context | First choice correct | Bits per character, lower is better |
|---|---:|---:|
| Overall frequencies | 12.8% | 3.857 |
| One character | 40.8% | 2.285 |
| Two | 49.4% | 2.068 |
| Three | 50.0% | 2.060 |
| Selected suffixes up to seven | 50.2% | 2.047 |

The variable-context automaton retains suffixes supported by at least 20 observations and a cumulative divergence of 16 bits from their shorter context, with single-symbol fallback and smoothing. The two-character model captures most of the measured improvement. Collapsing six common EVA sequences into single units reduces the selected model’s hit rate to 45.3%. Part of this predictability comes from the notation.

## Boundary recovery

Two models reading in opposite directions found 25,864 of 29,166 boundaries and inserted 2,648 extra ones. Precision was 90.7%, recall 88.7%, and F1, their harmonic mean, 0.897. Only 29.1% of fragments of at least 20 characters matched perfectly. Fixed context of up to three symbols on each side did slightly better overall (F1 0.899).

These models learned from boundary labels on other bifolios. Without examples of spacing, a rule based on peaks of next-symbol surprise achieved only 0.374. The result supports a learnable spelling convention. It does not identify a unique alphabet, cipher, grammar or semantic unit.

[Next-symbol scores](../../results/31/scores.tsv) · [Spacing](../../results/31/spacing.tsv) · [Transfer](../../results/31/transfer.tsv)
