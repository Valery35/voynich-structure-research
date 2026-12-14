# What survives information loss?

[Русский](../ru/update.md) · [Project](../../README.md) · [Tables and methods](../../experiments/update/README.md)

**Second interim report · 14 December 2026 · Selected results from stages 45–71**

Does regular writing imply that the original message survived intact? Two different passages of Dante produce identical output under a simple rule. In a separate experiment, shuffling nearly all letters preserves every one of 44,430 binary choices. These counterexamples limit what we can infer from manuscript statistics. The language and the historical writing process remain unknown.

## Positive findings in the manuscript

**Sign position helps predict visible boundaries.** Within readable Currier B spans we ignored spaces while retaining breaks between spans. The table counts occurrences whose first or last sign coincides with the edge of a transcription unit. We do not know whether such units are words.

| Form | ZL total | Initial | Final | IT total | Initial | Final |
|---|---:|---:|---:|---:|---:|---:|
| q | 4066 | 4043 | 0 | 4070 | 4048 | 0 |
| ey | 2609 | 0 | 2560 | 2602 | 0 | 2566 |
| edy | 3920 | 0 | 3878 | 3909 | 0 | 3878 |

[Stage 71 counts by hand](../../results/update/71/positions.tsv). ZL and IT are two readings of the same manuscript. Including all preceding e signs yields 12 initial extended forms in each reading. Even among the other 7,292 e signs in ZL only 48 are initial. Both the choice of unit and the positional preferences of its components matter.

**Identical local contexts permit different continuations.** We coded ey as zero and edy as one. A switch is a change between consecutive observations in one span. ZL has 2,227 switches in 5,814 transitions. In hand 3, edy followed by the intervening string qoke leads to 58 ey and 58 edy outcomes. IT gives 59 of each. Even choosing the majority outcome for each preceding form and exact intervening string on the entire ZL sample leaves at least 683 errors. This bounds the predictor. The number of scribal errors is unknown. [Counts](../../results/update/68/conflicts.txt)

### How the question evolved

Stages 45–53 examined neighbouring lines, margins and related pages. Four examples following aiin and daiin were insufficient to establish directional commands. A single hand in a single section could contain several groups of records. Counting these groups does not identify a language count.

Stages 54–59 tested ambiguous substitutions, anagrams and permutations. In one control a reversible permutation reproduced the statistic seen after a merger. Stages 61–66 varied units of analysis and compared forms with and without d. Mapping edy to ey produced short shared strings but could not identify an original spelling.

## Positive simulation results

**Two codebook changes can explain some A/B differences.** One reversible code kept 24 of 26 rules. Shared rules covered 92.93% of input letters in the Dante test segment. Both variants reproduced the shares of ee and ii among doubles within five percentage points. The repetition peak over lags 4–7 was at 6 for both models, whereas ZL A peaked at 5. We fitted the tables using some of these properties. [Rules](../../results/update/60/rules.tsv) · [Models](../../results/update/60/selected.tsv) · [Targets](../../results/update/60/targets.tsv)

**One omission can change many forms while preserving most switch locations.** In stage 68 Italian a toggles a state and e emits ey or edy. Skipping one a and its action inverts all later bits until reset. Equality between adjacent bits inside the inverted suffix survives. Omitting each trigger in turn changed 8.65 later forms on average across blocks, with a maximum of 104. At 10% random letter omissions the switch rate was 31.98% versus 32.19% without omissions. [Reach](../../results/update/68/reach.tsv) · [Rates](../../results/update/68/means.tsv)

**Different inputs can share a code.** In stage 69 a and i both emit B, but only a toggles the state. Two Dante passages spanning the words via and vai yielded the following match. Spaces separate letter codes for clarity.

```
e v i a p e   →   ey C B B eS edy
e v a i p e   →   ey C B B eS edy
```

Local context around a single B predicted its role in held-out blocks with 73.09% balanced accuracy. Word permutation retained 71.14%, while letter permutation gave 48.62%. [Prediction tests](../../results/update/69/prediction.tsv)

**Some boundaries can be recovered without a dictionary.** In stage 71 the algorithm knew the rule and approximate word scale. It had no individual word lengths, original letters or letter-code boundaries. The table shows means over six Dante blocks.

| Rule selecting the marker | Boundary precision | Recall | Words with both boundaries correct and no extra cuts |
|---|---:|---:|---:|
| Length parity | 24.70% | 25.11% | 4.02% |
| Length modulo three | 25.43% | 25.86% | 4.96% |
| Up to four letters versus five or more | 31.98% | 32.52% | 6.81% |
| Marker positions alone | 29.51% | 30.01% | 5.78% |

Only the short/long rule exceeded the position control in overall precision on the continuous stream. A correctly delimited segment still needs to be read. [All comparisons](../../results/update/71/means.tsv)

## Negative results and counterexamples

- **Fixed grille.** Across 21 recto/verso pairs in quires 13 and 20, we reflected recto and projected circles of radius 30 at leaf height 1,600. They covered 100 switches among 253 eligible verso sites (39.53%). Random selection within the corresponding runs gave 39.91%. Registration is approximate. This conclusion covers the tested geometry only. [Leaves](../../results/update/67/pairs.tsv) · [Control](../../results/update/67/robust.tsv)
- **Repeated message.** We found 23 matching pairs of three-unit sequences at switch sites across hands and bifolios. [Simple sampling](../../results/update/67/repeats.tsv) predicted 5.69. [Preserving run alternation](../../results/update/67/runs.tsv) predicted 25.28, removing the excess. Paired flanking signs repeated less often than expected, an exploratory observation requiring follow-up.
- **Single visible trigger.** Even the best common candidate o is absent from 452 of 2,227 switching gaps in ZL. This excludes a rule requiring one invariant separate sign in every such gap. [Results by hand](../../results/update/69/best.tsv)
- **New spaces.** Five-sign cuts split 31.22% of probes in the merger model versus 0.26% in ZL. Closing at y forces the desired ending but gives only 392 distinct units per thousand versus 499 in ZL. [Segmentation tests](../../results/update/70/means.tsv)
- **Meaning from the binary sequence.** We retained e positions and word lengths while shuffling all other letters. Selecting the form of e by word parity preserved all 44,430 choices and 16,704 switches by construction. The control retains some source information. [Data](../../results/update/70/frozen.tsv)
- **Hidden manuscript words.** For visible ZL boundaries the parity model achieved 28.84% precision versus 43.00% with marker values hidden. In a separate masked-form test adding parity to a local predictor reduced loss by just 0.00139 bits per target in ZL and 0.00093 in IT. [Prediction comparison](../../results/update/71/compare.txt)

## Open questions

The transcription provides observable space positions. We have no ground truth for hypothetical plaintext breaks. We cannot yet distinguish meaningful input from all generators with similar constraints. The next test will specify a short spacing procedure in advance and assess transfer across scribes and Currier groups on held-out bifolios.

[Authorship and AI disclosure](../../AUTHORS.md) · [Reproduce the calculations](../../experiments/update/README.md)
