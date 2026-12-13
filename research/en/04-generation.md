# 4 · Can a test of order identify a message?

[Русский](../ru/04-generation.md) · [Project](../../README.md) · [Code](../../experiments/44/)

Two questions require different controls. How much text structure can a generator learn without seeing a target sheet? Given a page’s actual vocabulary, how much structure survives changes to the order? We used five mechanisms, including a known text with a reversible code and a deliberately concealed payload.

## Generate a line from learned preferences

Ten folds keep whole bifolios together. The generator receives the number of tokens in each uninterrupted fragment, the hand and Currier label. It samples an initial class, then a token from that class using frequencies on training bifolios. The first, middle and last positions have separate preferences. One version also consults the preceding token’s ending. It uses its own generated context while sampling.

Across 20 simulations per model the share of q-initial tokens preceded by a token ending in dy increased from 20.8% to 37.7%, versus 40.8% in ZL. Vocabulary size stayed near 4,816 versus 6,898 in the original. The model cannot invent unseen words.

When scoring the true continuation given its actual predecessor, 29,151 of 34,090 tokens were in the training vocabulary. On these, the ending improved log loss by 0.181 bits per token on average and helped 48 of 50 bifolios. IT gave 0.167 bits and 49 of 50. We designed this two-step model after predicting whole tokens directly had worsened log loss. The results are exploratory.

## Reorder a page

For each adjacent pair X Y within a line fragment, score +1 if the pair occurs on another bifolio and −1 if Y X occurs there. Both directions, neither direction or identical tokens contribute zero. Divide the sum by the number of pair locations. In ZL, 6,420 forward and 4,896 reverse occurrences out of 29,166 positions give 5.23 percentage points. The index is rebuilt for each of 999 randomisations.

Each control text consists of 34,090 words placed in ZL’s layout. Each distinct word has a fixed unique code assigned by frequency rank, with extra codes for rare Latin forms. This retains repeated vocabulary and order. The simple shuffle preserves each page’s token counts, first and last characters at each slot, and dy endings. The strict one also matches token length, initial qo/ch/sh and endings iin/ey where applicable.

![Observed order minus control mean](../../assets/order-en.svg)

| Adjacent pairs | Original | Simple shuffle | Strict shuffle | Excess over strict | Adjusted p |
|---|---:|---:|---:|---:|---:|
| Caesar | 15.18 | 1.75 | 10.00 | +5.19 | 0.002 |
| Culpeper | 42.18 | 7.61 | 28.01 | +14.17 | 0.002 |
| Voynich ZL | 5.23 | 3.17 | 5.09 | +0.14 | 0.262 |
| Voynich IT | 4.41 | 2.75 | 4.36 | +0.05 | 0.396 |

Apart from p, units are percentage points. Differences use unrounded inputs. One-sided p values use Holm correction for two distances within each regime. At separations of 2–4 token positions the strict excess was +0.30 in ZL (p = 0.050) and +0.15 in IT (p = 0.328). Strict shuffling changes about 6,154 ZL positions. Randomly restricting simple shuffles to about 6,150 changes still leaves +0.93 for neighbours. Which positions can change matters. Conditioning may preserve some meaningful content.

## Two counterexamples

**Order without adding a message.** A fixed pseudorandom table assigns preferences to ordered pairs. Choose the most preferred available continuation with the required edges. Across 25 seeds this produces an average score of 6.63 percentage points, above ZL’s 5.23. It inherits the page inventory. It is not a full historical reconstruction.

**A message without detectable excess order.** Number the M distinct arrangements of a group of tokens with matching edges. Read floor(log₂ M) payload bits and add an independent uniform key modulo M. The resulting arrangement is uniform for every payload. Decode by subtracting the key. We recovered 4,803 bytes of normalised Latin, 693 words of Caesar, from our artificial text. This is a demonstration with a supplied key. There was no extraction of Latin from MS 408.

Across 200 reproducible keys, either distance passed a 5% family threshold in 7 trials with the payload and 5 with an empty payload. The same 999 reference shuffles were used for both. The method detects some ordering conventions. It cannot settle whether an unknown script conveys meaning. A stronger test would predict independently annotated, unseen illustration features while controlling for hand and section.

[Prediction](../../results/44/factor.tsv) · [Simulations](../../results/44/replica_stats.tsv) · [Order](../../results/44/scores.tsv) · [Keys](../../results/44/key_trials.tsv)
