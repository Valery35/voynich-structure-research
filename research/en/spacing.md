# ASTRA · Fourth interim report

[Русский](../ru/spacing.md) · [Code and methods](../../experiments/spacing/README.md) · [Previous report](third.md) · [Sources](../../data/README.md)

**Knowing where a space falls helps recover a masked sign. Physical gap width has yet to provide a consistent additional clue.** This result concerns the structure of the writing. Sign meanings, the underlying language and the existence of a cipher remain open questions.

## A worked example

Mask the `y` in `opchey.dain` on f76r, line 40. An EVA dot marks a boundary, and we count `ch` as one sign. The visible context is `ch e ? d a`. Among 13 matches in Currier A, seven have `o` and six have `y`. Requiring a single boundary immediately after the missing sign leaves five matches in ZL and six in IT. All give the correct `y`. We selected this illustration after the analysis.

## Recovering signs across bifolios

ZL and IT agree on the unspaced signs in 1,635 lines across 45 bifolios. These are two readings of the same manuscript. For each five-sign window we search other bifolios for the same four visible signs. Accuracy below covers ZL targets with at least one such match. If no match survives the spacing constraint, the model keeps its original prediction.

| Training → test | Matched / total | Signs only | With four gaps |
|---|---:|---:|---:|
| A → A | 9,577 / 11,797 | 68.88% | 69.83% |
| B → B | 40,228 / 43,339 | 75.04% | 76.35% |
| A → B | 30,573 / 43,339 | 59.68% | 60.35% |
| B → A | 9,498 / 11,797 | 59.15% | 60.18% |

[Accuracy and coverage](../../experiments/spacing/reconstruction.tsv) · [Feature comparisons](../../experiments/spacing/adjusted.tsv)

The boundary to the right generally helps more than the one to the left. With fixed evidence weight, the B → A gain in ZL is 0.040 versus 0.009 bits per target. IT shows the same direction. Once both immediate boundaries are known, adding the two outer ones hurts the ZL prediction. A distinct uncertain-space category gives no consistent advantage.

Accuracy tracks the top choice. Log loss also penalizes confident mistakes. In ZL the original A → B model loses 0.029 bits despite more correct top choices. [Shuffles](../../experiments/spacing/control.tsv) preserving page, paragraph-start status and the signs on either side of each gap support an advantage of the observed order only for B → A in both readings. This exploratory test uses 199 permutations without a correction across all variants.

## New training-size control

B contains almost four times as many windows. We drew 100 subsets of 11,797 from the 43,339 B windows to match the size of A. Each comparison uses the same eligible A targets for both models in that draw.

| B → A gain in bits at fixed evidence weight | ZL | IT |
|---|---:|---:|
| Full B training on each draw’s targets | 0.0446 | 0.0502 |
| Reduced B training on the same targets | 0.0198 | 0.0216 |

[Results](../../experiments/spacing/transfer.tsv). Matching the sample size more than halves the gain under this adjustment. The original model changes in the other direction. Sample size interacts with probability estimation. Windows overlap and the sections and hands have different representation. These results cannot establish whether A arose by shortening B or whether any message was lost.

## Evidence from scans

In stage 133 [retaining spaces](../../experiments/spacing/alphabet.tsv) reduced prediction error for the next non-space sign by 0.041 bits in ZL and 0.043 in IT. Ordinary word boundaries can also provide this information.

Stage 134 detected 47,353 clear intervals on 20 pages of quire 20 without transcription input at extraction. They include openings inside signs. We imposed three classes to test a hypothesis. Twelve-gap windows containing all three classes yielded 30,016 matching pairs across bifolios with differing letter anchors. Preserving adjacent transitions gave an expectation of 17,088. Shuffling whole groups between wide gaps raised it to 29,551 (p = 0.126). Restricting the comparison to strips that could change gave p = 0.278. See [repeat counts](../../experiments/spacing/repeats.tsv), methods 2 and 3. Windows overlap, so the pair count cannot be read as a count of independent phrases.

Stage 135 separately measured gaps between transcription-aligned signs in A and B scans. After accounting for ZL, adding width worsened predictions by 0.0085 and 0.0160 bits in the two directions. Alignment is imperfect. Evidence for treating gap width as a separate letter remains insufficient.

## From line order to spacing

- **105–124.** Local context partly recovers `d` positions. We could neither reliably classify individual instances as control or content signs nor reconstruct the overall line order using proposed commands.
- **125–131.** Initial `p/t` choices before `ch/sh` remained associated with the following form after [layout controls](../../experiments/spacing/layout.tsv). Line position effects for `y/d` weakened on additional data. None of ten primary ZL [memory and reset tests](../../experiments/spacing/memory.tsv) survived Holm correction. Sparse transitions limit power for weak memory.
- **Next test.** Match A and B within one section on bifolio count and evaluate a prespecified rule on unused pages. This would help separate scribal effects from sampling differences.

This selective review covers findings through ASTRA-135 plus a size control. It does not include a separate stage 132 audit. [Authorship](../../AUTHORS.md) · [Rights](../../NOTICE.md)

[Next · Fifth report and ASTRA Memory v2](memory.md)
