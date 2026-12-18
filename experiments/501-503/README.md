# ASTRA 501–503 · What goes between shey and chedy?

[Русский](https://astra-voynich.burblingblock8.chatgpt.site/503.ru.html) · [Logic of the manuscript](https://astra-voynich.burblingblock8.chatgpt.site/logic.html#fields503) · [Research report](https://astra-voynich.burblingblock8.chatgpt.site/report.html#results503) · [Code and data](https://github.com/Valery35/voynich-structure-research/tree/v1.1.0/experiments/501-503)

## What the words do

EVA represents manuscript signs in Latin characters. On [folio 75](https://collections.library.yale.edu/iiif/2/1006208/full/full/0/default.jpg), the second part of line 22 repeats the opening and closing words of the first sequence.

> odar **shey qokain chedy** ⟨gap⟩ or **shey kar chedy** sar

Here `shey` opens the sequence and `chedy` closes it. The middle position takes `qokain`, `qokaiin`, `okain`, `okaiin`, as well as `kar` and `qokal`. We can describe a word’s position more precisely than its meaning. A dose is one possible interpretation.

| Sequence | Hand 2 | Hand 3 | Both |
|---|---:|---:|---:|
| shey … chedy | 3/5 | 3/3 | 6/8 |
| chey … chedy | 0/4 | 0/6 | 0/10 |

The numerator counts the four `okain` forms. The denominator counts all readable middle words in Currier B in ZL. A second transcription, IT, gives 6/8 and 0/9. These are two readings of the same pages. In `chey … chedy` the most frequent middle word is `qol`. Both transcriptions place it at f82r.21, f81v.25, f104v.4 and f111v.32. Hand 2 wrote the first two lines and hand 3 the others.

Omitting any single bifolium preserves the direction of the difference. We shuffled family membership within each hand and final word, comparing the strongest contrast across 37 ZL endings. Four of 5,000 permutations matched or exceeded it. Keeping the bifolium fixed as well raised this to 523 of 5,000. The evidence for a manuscript-wide rule is weak. We selected the family and opening words after inspecting the data.

## Twelve sequences

Each occurs at least three times in B in ZL. None meets that threshold in A. We examined 6,511 windows in A and 16,649 in B in ZL. Spacing matters. IT agrees at 32 of 42 locations. Substring searches ignoring spaces recover 41 of 42, sometimes within longer words.

|Triple|ZL|IT|Hands ZL|Hands IT|
|---|---:|---:|---|---|
|chedy qokeey qokeey|3|3|3|3|
|chey qol chedy|4|4|2, 3|2, 3|
|l s aiin|3|1|2, 3|3|
|ol chedy qol|3|2|2|2|
|ol s aiin|5|4|2, 3|2, 3|
|ol shedy qokedy|5|5|2|2|
|or aiin ol|3|3|2|2|
|or or aiin|3|2|2, 3|2|
|s aiin chey|4|1|2, 3|3|
|shedy qokedy qokeedy|3|3|2|2|
|sheedy qokedy chedy|3|3|2|2|
|shey qokain chedy|3|2|2, 3|2, 3|


## Testing the generator

We used [Alexandre Bouchard’s generator](https://github.com/alxbouchard/voynich-research/tree/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication) ([PAZ](https://paz.team/), Montréal). Bouchard published the code and settings. We used V6 at commit `816e49d`. In a local copy, ASTRA added a choice of prefix based on the preceding ending, block copying and phrase insertion. ASTRA is responsible for these modifications, results and interpretations.

**501 · Word openings.** In Currier B, initial o including qo is 41.68 percentage points more frequent after n than after l. The original V6 gives −1.76 points and the modified model gives 39.54. For A we observe 13.07 and obtain 11.52 after adjustment. We estimated separate probabilities for A and B.

**502 · Copying.** Copying four words and changing the first gives 310.1 occurrences of repeated triples on average against 310 in ZL. With separate pools of examples, only 5 occurrences have a match across A and B against 39 observed. We chose the settings after examining the manuscript.

**503 · Variable middle words.** Learning from other bifolia gives 236.5 repeated occurrences in B against 230 observed. Within hands 2 and 3 the model yields 85 and 89 against 127 and 44. Inserting a fixed list of twelve sequences yields 9 frequent triples. Inserting an artificial list with words rearranged yields 8.9.

When we preserve adjacent pair counts on each B page and shuffle right neighbours for a given middle word, 500 trials yield an average of 11.42 frequent triples. The manuscript has 12. The count alone cannot establish that the scribes followed a shared instruction.

Studies 501–503 include 156, 180 and 144 simulations respectively. We divided 48 bifolium codes into five folds, estimating vocabulary and probabilities on four and testing on the fifth. The twelve sequences selected across B serve as a demonstration. In the learned variants, selection was repeated within the training folds. Line lengths and paragraph boundaries came from the manuscript.

## French month annotations

Ten months are named in Latin script on the zodiac diagrams. `mars` means March and `may` means May. April and May each appear twice. René Zandbergen attributes the labels to a later hand. The spellings point to a French tradition. Their precise dialect, place and date remain uncertain. They do not identify the language of the main text.

[Calendar table and scans](https://astra-voynich.burblingblock8.chatgpt.site/report.html#calendar) · [Zandbergen’s readings](https://www.voynich.nu/writing.html#zodiac)

[Sources and transcriptions](https://github.com/Valery35/voynich-structure-research/blob/main/data/README.md) · [First comparison with Bouchard](https://astra-voynich.burblingblock8.chatgpt.site/500.html)

## Reproduction

Use Python 3.11 or later. Put ZL3b-n.txt and IT2a-n.txt in a phase432 directory next to phase501. In each stage directory follow the shell commands in its README in order. The scripts fetch Bouchard’s pinned code and settings, check SHA-256, then generate detailed line tables and local reports. The distribution contains aggregate results. The source transcriptions and third-party generator remain with their authors.

[501](phase501/) · [502](phase502/) · [503](phase503/) · [ZL / IT](../../data/README.md)
