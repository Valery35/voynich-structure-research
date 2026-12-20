# How the Voynich manuscript is organized

[Русский](../ru/astra-1.md) · [Website](https://astra-voynich.burblingblock8.chatgpt.site/report)

<a id="intro"></a>

## Introduction

We studied how scribes divided the text into entries and connected them to drawings. We compared hands, labels and recurring passages across the manuscript.

**Main finding.** Text by one scribe helps predict the order in which another scribe wrote two adjacent words. Across Hands 2 and 3, the model scored 69–72% of the available points. After shuffling, the score was close to 51%.

On individual folios we can link a label to a particular line. A book-wide system of references has yet to emerge. The language, word meanings and proposed numerical scale remain unresolved.

## Contents

- [Notation and terminology](#terms)
- [Materials and methods](#methods)
- [Results](#results)
- [Word and paragraph boundaries](#boundaries)
- [Word order across scribes](#order)
- [Drawings, labels and cross-references](#labels)
- [Numbers, doses and plant properties](#numbers)
- [Calendar and zodiac](#calendar)
- [Baths and treatment methods](#baths)
- [Compilation and copying errors](#compilation)
- [Tests of individual hypotheses](#checks)
- [Conclusions](#conclusions)
- [Sources and data](#sources)

<a id="terms"></a>

## Notation and terminology

**How to read `f89v2.5 — sheol`.** Turn to the second panel on the back of folio 89. Position 5 in the transcription is a label beneath a drawing. The Latin letters on the right represent written signs. Their pronunciation is unknown.

| Notation | Meaning in this report |
|---|---|
| MS 408 | Shelfmark of the manuscript at Yale University’s Beinecke Library |
| f116, f116r, f116v | Folio 116, its front (recto) and its back (verso). A folio is a leaf with two sides |
| f80r.45 | Line 45 on the front of folio 80. For a label, the number after the dot identifies its position in the transcription |
| EVA | European Voynich Alphabet, a way to represent the signs in Latin letters. Two letters such as ch can represent a single manuscript sign |
| IT, ZL | Two transcriptions of the same manuscript. IT is Takeshi Takahashi’s reading. ZL is the reading by René Zandbergen and Gabriel Landini |
| Word, stem, ending | A word is a group of signs between transcribed spaces. We separate stems and endings to compare similar forms. Their grammatical functions are unknown |
| pch-, -ain, q…n | A word beginning, an ending and a form with known outer signs. The ellipsis stands for a variable sequence |
| Hands 1–5 | Groups of pages attributed on handwriting evidence to five proposed scribes |
| Currier A and B | Two text groups with different sign frequencies and combinations. The code 2B combines the hand number with the text group |
| Bifolium, quire | One folded sheet of parchment makes two leaves, a bifolium. Nested sheets form a quire. T1–T6 are ASTRA’s codes for the bifolia of Quire 20 |
| I, II, III, IV | Provisional levels assigned by the researchers. We have no independent evidence that the manuscript uses Roman numerals |

### Reading a transcription

**IVTFF** stands for Intermediate Voynich Transliteration File Format. EVA specifies how to represent signs. IVTFF stores those readings alongside their location and layout. The following IT excerpt shows a label and the first four words of the paragraph below the drawings.

```text
<f89v2.5,@Lf>     sheol
<f89v2.7,@P0>     <%>kosar.sheol.s.aiin
```

- **f116r** refers to the entire front of folio 116. No line number is specified.
- **f89v2.7** is position 7 on the second panel of the verso of folio 89. The numbering includes labels, so the first line of running text here is numbered 7.
- **Lf** identifies a label and **P0** a line of paragraph text in this example. The marker `<%>` indicates a paragraph opening. Transcribers supplied the markup.
- A dot within the text marks a clear space and a comma an uncertain one. IT reads `s.aiin` and ZL reads `s,aiin`. Both agree on `kosar.sheol`, so the later disagreement leaves the label match intact.
- **M5** and **T1** identify sheets in ASTRA. For example, f80r belongs to M5 in Quire 13 and f103v to T1 in Quire 20. These codes let us exclude every side of a sheet from training together.

[Manuscript glossary](lexicon.md)

<a id="methods"></a>

## Materials and methods

We used [manuscript images](https://collections.library.yale.edu/catalog/2002046), the [IT 2a](https://www.voynich.nu/data/IT2a-n.txt) and [ZL 3b](https://www.voynich.nu/data/ZL3b-n.txt) transcriptions and [hand attributions](https://www.voynich.nu/writing.html#davis). Each question required a different sample. Boundary tests needed continuous text, paragraph comparisons needed consistent markup, and matches to illustrations required legible labels.

For prediction tests we separated the data used to estimate frequencies from the test material. Both leaves of a sheet, including their reverse sides, stayed together. For tests across hands we estimated frequencies from a different scribe. Individual case studies report the relevant positions, including disagreements between IT and ZL. Agreement means two readers transcribed the same artifact alike.

<a id="stats"></a>

### Reading the statistics

**Precision** is the fraction of proposed matches that are correct. **Recall** is the fraction of known cases found. A rule that finds 180 genuine beginnings and flags 15 additional lines has precision 180 / 195. With 652 known beginnings, its recall is 180 / 652. **F1** is their harmonic mean. A low value for either measure brings it down.

A **randomized control** repeats a calculation after shuffling the data. The fraction of permutations giving a result at least as strong as the observed one estimates the p-value. It does not give the probability that a hypothesis is true. **Loss in bits** increases when a model assigns less probability to the outcome that actually occurs. On the same examples, lower loss is better.

<a id="findings"></a>

<a id="results"></a>

## Results

### Findings by subject

**Material and production.** The radiocarbon interval 1404–1438 dates the parchment. Five attributed hands enable comparisons of writing practices. A single workshop, levels of training, compilation from loose notes and simultaneous encoding remain hypotheses. Differences between modern transcriptions cannot measure scribal errors.

**Pictures and labels.** On f89v2, label 5 and the second word of line 7 read `sheol`. The next label `chokam` differs by one sign from `chkam` in line 10. Exact and approximate matches are distinct. The exact match cannot tell us which plant part is depicted.

**Numbers and medicine.** Four strokes and a flourish are visible on f77r.33. Counting them is reproducible. Reading IV, a unit or a degree of action requires separate evidence. European prescriptions distinguish proportions, durations and repetitions. Comparison with Avicenna has established no numerical scale.

**Calendar and language.** Later annotations in ordinary script name ten months on twelve diagrams. French parallels concern the annotations. They cannot place production of the main text in Hainaut.

### Dictionary and language controls

Agreement covers 4 of 4 loci for `cpheor`, 81 of 88 for `cheody` and 93 of 114 for `sheol`. The denominator includes loci where either transcription records the form. Shared spelling does not establish a shared meaning. The phrase `dain chey` occurs at eight agreed loci across the comparable corpus, three in the index of 148 entries.

Among 5,214 comparable loci, only starred entries in Hand 3 contain both Currier A and B when holding hand and subject constant. All 80 A lines belong to f58. There are 1,071 B lines. Twenty forms occur on both sides of f58 and all six bifolia of Quire 20. These are candidates for replication. A single leaf can differ in source material, subject matter or layout.

### Boundaries and word order

A word order model trained on one hand scored 69–72% of the available points on another hand, compared with about 51% after shuffling. [Test design](#order).

**Entry boundaries.** A model trained on Hand 2 in the bathing section used the previous line’s word count relative to the page median and the presence of p or f in the current line. In Hand 3 in Quire 20 it detected 166 of 258 marked starts in ZL and 157 of 262 in IT, with zero and one false positives respectively. The index includes all 148 starts selected in both transcriptions.

ZL marks a star at 141 of these starts. Both boundaries agree in 136 cases. Of these, 129 have no further star marked inside. We used those 129 entries to test word order. In 34 of them both transcriptions show the same pair from the two groups below on the same line.

### Order of two groups of words

A word ending in `an, ain, aiin` or `aiiin` precedes `chey, cheey, chedy, cheedy, shey, sheey, shedy` or `sheedy`. Examples include `daiin sheey` on f103v.34 and `saiin shey` on f103v.36.

Each cell gives the observed count of adjacent pairs and the mean after shuffling words within lines, keeping the first word fixed. We ran 999 permutations for the 129 entries and 1,999 for the other samples.

| Sample                                   | ZL          | IT           |
|------------------------------------------|-------------|--------------|
| 129 entries                              | 55 / 39.54  | 66 / 49.86   |
| Hand 3, Quire 20 outside all 148 entries | 100 / 56.47 | 113 / 67.03  |
| Hand 2, bathing section                  | 158 / 98.31 | 175 / 114.52 |
| Hand 2 outside quires M and T            | 26 / 25.99  | 28 / 27.99   |

Pairs occur more often than expected in the bathing section and Quire 20. This excess disappears elsewhere in Hand 2. Bifolia differ within Quire 20, with a large contribution from folios 103 and 116. Both transcriptions represent the same manuscript. These tests are exploratory and some folios informed earlier hypotheses.

### Picture labels and limits of interpretation

In 39 entries, distinct words match pharmaceutical and bathing labels. Six shared forms were excluded. Randomly combining the two indicators within bifolia and ten-word length bands gives a mean of 35.67 entries. The central 95% range is 31 to 40. These matches cannot reliably identify the procedure associated with a recipe.

The following sections examine word boundaries, word order across hands and links to captions. Month names in conventional script do not establish the language of the main text. Proposed doses, properties and plant names lack confirmed translations.

[Index of 148 entries](https://astra-voynich.burblingblock8.chatgpt.site/entries.html) · [Manuscript logic](https://astra-voynich.burblingblock8.chatgpt.site/logic.html#results)

TSV · [Entries](https://astra-voynich.burblingblock8.chatgpt.site/572-catalog.tsv) · [Labels](https://astra-voynich.burblingblock8.chatgpt.site/572-links.tsv) · [Line-end control](https://astra-voynich.burblingblock8.chatgpt.site/572-ends.tsv) · [Entry groups](https://astra-voynich.burblingblock8.chatgpt.site/572-groups.tsv) · [Pairs by line](https://astra-voynich.burblingblock8.chatgpt.site/572-pairs.tsv) · [Permutations](https://astra-voynich.burblingblock8.chatgpt.site/572-checks.tsv) · [Other texts](https://astra-voynich.burblingblock8.chatgpt.site/572-transfer.tsv) · [Bifolia](https://astra-voynich.burblingblock8.chatgpt.site/572-position.tsv) · [Label matches](https://astra-voynich.burblingblock8.chatgpt.site/572-joint.tsv)

### Where the model falls short

In the reverse direction, from Quire 20 to bathing, ZL gives 52 true starts and 61 false positives, IT 51 and 67. Transfer is directional. Outside the 148 entries, with both line endpoints fixed, the pair excess persists on four of the five bathing bifolia in both readings. On M-4 both give six pairs against expectations of 7.28 and 9.86. Bifolium comparisons are descriptive.

Bathing and starred entries share 30 triple matches in ZL and 23 in IT. Preserving adjacent pair counts within each page raises the expected counts to 28.38 and 22.85. The example `shedy qotain oteedy` on f79r.41 and f108v.30 merits comparison but cannot tie a procedure to a recipe.

[Dictionary](https://astra-voynich.burblingblock8.chatgpt.site/lexicon.html) · [f58](https://astra-voynich.burblingblock8.chatgpt.site/bridge.tsv) · [ZL / IT](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/lexicon) · [Methods and data](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/571-572) · [Parchment](https://www.voynich.nu/origin.html#creation)

<a id="boundaries"></a>

## Word and paragraph boundaries

1. **Spaces.** We removed separators. At each position one model estimated the likelihood of a boundary from preceding signs and a second model used following signs. We compared the recovered spaces with the transcription, counting extra spaces, missing spaces and entire passages with no boundary errors.
2. **Paragraphs.** In 652 paragraphs with matching boundaries we flagged lines whose first word began with pch- or pol-. How often did a flagged line open a paragraph? How many of all paragraph openings did this find?

The model recovered **25,864 of 29,166 spaces (88.7%)**. It missed 3,302 boundaries and inserted 2,648 extra spaces. Of the spaces it supplied, 90.7% matched the transcription. Among passages at least 20 signs long, only **29.1%** had every boundary correct. Errors can accumulate even when individual predictions are accurate.

In IT, 180 of 195 lines beginning with pch- or pol- open a paragraph. The rule has 92.3% precision and finds 180 of 652 openings, or 27.6%. The other 472 paragraphs begin differently. In ZL, 159 of 173 flagged lines open paragraphs.

[Boundary experiment](https://github.com/Valery35/voynich-structure-research/blob/main/research/en/01-prediction.md) · [Openings by hand](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/429/control.tsv)

<a id="order"></a>

## Word order across scribes

1. **Order.** We divided continuous runs in long lines into groups of eight words. We swapped positions 2 and 3, 4 and 5, and 6 and 7 in separate trials, excluding identical words. For each arrangement we examined the three affected joins. From another hand we counted how often each final sign occurred next to the following initial sign. We added 0.5 to each count so an unseen pair would not bring the score to zero. We multiplied the three values and selected the higher scoring order.
2. **Control.** For each of the eight positions we shuffled words between groups from the same hand and sheet. This preserved word frequencies by position while disrupting adjacency. We repeated the procedure 500 times. This tests the contribution of neighboring words. Grammar, thematic repetition and copying habits could all contribute.

| Training → test hand | IT | ZL | Mean after shuffling, IT / ZL |
|---|---:|---:|---:|
| Hand 2 → 3 | 71.96% | 70.84% | 50.86 / 50.65% |
| Hand 3 → 2 | 71.13% | 69.32% | 50.79 / 50.75% |
| Hand 1 → 3 | 69.07% | 65.49% | 50.61 / 50.37% |
| Hand 3 → 1 | 63.01% | 59.60% | 50.65 / 50.73% |

**Where 71.96% comes from.** On seven sheets attributed to Hand 3, the Hand 2 model preferred the manuscript order 1,619 times and the swap 451 times. It gave equal scores 589 times. Awarding half a point for each tie gives (1,619 + 589 / 2) / 2,659 = 71.96%. Several swaps could come from one line, so the 2,659 comparisons are not independent observations.

**When the two orders score equally.** Line f80r.45 reads `shedy qokan chedy qotain`. Swapping qokan and qotain preserves every join because both words start with q and end with n. Distinguishing them requires evidence about their interiors. Equal scores tell us nothing about whether they mean the same thing.

[Correct choices, errors and ties](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/422/order.tsv) · [Control with 500 permutations](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/422/positions.tsv)

<a id="swarm"></a>

### Similar words on nearby lines

In [F-021](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/389), Voynich Swarm looked for a one-edit variant of each word at least four characters long. Such matches occurred more often one line above than four lines above. The difference was 2.63 percentage points overall, 0.34 for Currier A ([F-042](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1088)) and 3.15 for Currier B ([F-044](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1366)). The result for B passed the shuffle test. The result for A was consistent with chance. These two tests alone cannot establish a difference between A and B.

In [ASTRA’s exploratory test](https://github.com/Valery35/voynich-structure-research/tree/main/collaboration/swarm/pilot) we excluded exact repeats and balanced the number of candidate words of each length. On public practice pages the difference was 1.95 percentage points for ZL and 1.35 for IT. The interval for IT includes zero. [Voynich Swarm ledger](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/f0c158cc6cffd4cf17d127060427cac55e1a0343/ledger/ledger.jsonl#L320) · [Comparison of tests](https://github.com/Valery35/voynich-structure-research/blob/main/collaboration/swarm/README.md)

<a id="bttp"></a>

### Which pairs occur on all four sides of a bifolium?

[BTTP](https://x.com/BTTP1605/status/2134585783352795342) looked for the same adjacent word pair on all four sides of a folded sheet. Two of 26 complete bifolia with plants on every side met this criterion. We found `chol daiin` on f10 and f15 and `chol chol` on f42 and f47. When we paired folios within each quire while preserving the mix of Currier A and B pair types, one arrangement in fifteen produced at least two such bifolia. This checks a pattern selected after inspection.

On [f56v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006185) the pairs overlap in `chol chol daiin`. Line 15 has `otchol` before the triple and `chotaiin` after it. In Takahashi’s reading, line 16 starts with `sokchol` and ends with the triple. Across 110 pages, this is the only within-page repetition of any triple in both ZL and Takahashi. The count outside this page depends on the reading of [f47v.9](https://www.voynich.nu/q06/f047v_tr.txt).

We then tested where repeats occur in generated books. No bifolium shared a pair across all four sides in 30 V6 runs or 12 runs of our four-word copying model. These series use the same manuscript pages. Neither tests word meanings. [Protocol, readings and counts](https://github.com/Valery35/voynich-structure-research/tree/main/collaboration/bttp)

[Scans, ASTRA 500–503 and Zipf’s law](https://astra-voynich.burblingblock8.chatgpt.site/bttp.html)

<a id="results503"></a>

### What goes between shey and chedy?

On f75r.22 a scribe wrote `shey … chedy` twice, first with `qokain` in the middle and then with `kar`. Across two hands we found eight instances. Four closely related forms account for six of them.

We used [Alexandre Bouchard’s generator](https://github.com/alxbouchard/voynich-research/tree/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-19-fabrication) ([PAZ](https://paz.team/), Montréal). When we preserve adjacent pair counts on each B page and shuffle right neighbours for a given middle word, 500 trials yield an average of 11.42 frequent triples. The manuscript has 12. The count alone cannot establish that the scribes followed a shared instruction.

[Twelve sequences and the model test](https://astra-voynich.burblingblock8.chatgpt.site/503.html)

<a id="labels"></a>

## Drawings, labels and cross-references

**Illustrations and entries.** We compared each legible label with whole words in running text on the same panel. Matches requiring an omitted sign counted separately. Across sections we looked for sets of at least three shared forms and compared their number with the count after shuffling words.

We checked 16 label positions against 12 lines in three paragraphs on f89v2. IT has 15 fully legible labels and ZL has 14. Both transcriptions yield the same single exact match.

| Label position | Running text | Result |
|---|---|---|
| 5, sheol | Line 7, kosar sheol … | Exact match at the second word |
| 6, chokam | Line 10, … daiin chkam | One o is missing in the text |

We can identify the repeated label. This occurrence alone cannot tell us whether sheol names a plant, part of it or a product derived from it.

A wider search across 58 label series and 652 paragraphs found **10 matching sets across hands**. Shuffling words yielded an average of 11.95. Sets of this size give us no reliable way to assign recipes to drawings.

[Yale image](https://collections.library.yale.edu/iiif/2/1006234/full/full/0/default.jpg) · [All 16 positions](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/432/panel_check.tsv) · [Shuffled comparison](https://github.com/Valery35/voynich-structure-research/blob/main/results/265-283/280-tests.tsv)

### Links between sections

Both transcriptions place `otaiin otain` on zodiac diagram f72r1.9, in the bathing section on f78v.31 and in the final quire on f106v.29. No triple spans all three in this test.

Identifying an object requires using its label to distinguish the right description from similar entries. A shared pair alone cannot do that.

<a id="numbers"></a>

## Numbers, doses and plant properties

### Six positions on folio 96

The plant on f96r has a drooping tip. Line 5 contains `daiin chodaiin`. Removing the shared ending aiin leaves the stems d and chod. The proposed scale assigns I to an, II to ain, III to aiin and IV to aiiin. This gives a tentative reading of “property D, degree III” and “property CHOD, degree III.” Splitting the second word as cho plus daiin allows a different interpretation, a qualified repetition of the first form.

| Line on f96r | IT | ZL | Proposed degrees IT / ZL |
|---|---|---|---|
| 3 | toaiin | toaiin | III / III |
| 5 | daiin | daiin | III / III |
| 5 | chodaiin | chodaiin | III / III |
| 8 | daiin | daiin | III / III |
| 11 | aiin | aiin | III / III |
| 12 | cheodain | cheodaiin | II / III |

The five agreements show that both transcribers recorded the same endings there. The last line shows what one disputed stroke can change. Even unanimous readings would still require an external check on III, such as an independently established count of the objects described.

[Drawing and line comparison on f96r](https://astra-voynich.burblingblock8.chatgpt.site/logic.html#f96r) · [30 illustrated entries](https://astra-voynich.burblingblock8.chatgpt.site/cards.html)

### Distinguishing an index, a count and a dose

An index can be checked against the order of drawings, a count against visible parts and a dose against proportions in related recipes. Each proposed reading needs its own test.

In two passages after `qokeey`, the count of i strokes plus the selected o totals three. Other bifolios showed no excess over chance. Only two marked paragraphs in quire 20 begin with `qokeey`. The reading “take” and the proposed dosage units remain hypothetical.

### Comparison with Avicenna’s Canon

**Numbers and properties.** We assigned provisional levels by counting i signs before n, then checked whether readings survived a change of transcription. For an external comparison we used Book II of Avicenna’s *Canon of Medicine*. First we tested whether frequency and position would reveal known headings. Next we tested eight ways to map two pairs of manuscript forms to four medicinal qualities. Success required improved predictions of a masked degree on another sheet.

After we removed the drug names, the heading “Essence” stood out in initial position in 594 of 789 entries of the *Canon*. “Nature” opened the second segment in 212 of 729 entries with a continuation. Randomizing internal segments gave a mean of 70.5. Position can recover headings in a known reference book.

In the manuscript the most frequent second-line openings differ across Hands 1, 2 and 3, respectively dsh-, ytc- and ych-. The comparison has a limitation. A physical line break may fall within a single topic.

Using 121 manuscript passages and 88 formulas from Avicenna, we tested whether al/ar and ch/sh might represent heat, cold, dryness and moisture. Approximately 94% of 2,000 random permutations matched or exceeded the observed fit. On held-out sheets the average loss rose from 1.132 to 1.237 bits per example. The proposed meanings made degree predictions worse.

[Compare mappings in the interactive table](https://astra-voynich.burblingblock8.chatgpt.site/421.html) · [Four qualities](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/421) · [Order of headings](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/429/order.tsv)

<a id="calendar"></a>

## Calendar and zodiac

### The month names are unencrypted later additions

The names in the centres of the diagrams include mars and may, written in the Latin alphabet. [René Zandbergen](https://www.voynich.nu/writing.html#zodiac) attributes them to a later hand on palaeographic grounds. The writer and the date remain unknown. The French features of these words tell us about the annotations. The language of the main text remains unidentified.

Twelve zodiac diagrams preserve ten month names. Aries has two April inscriptions and Taurus has two May inscriptions. January and February are missing from the surviving sequence. The contents of the lost folio 74 are unknown.

Two fifteenth-century calendars in French provide the comparison. The Walters Art Museum holds both the [Hours of the Use of Amiens, W.262](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W262_tei.xml), folios 3r–12r, and the [Book of Hours W.269](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W269_tei.xml), folios 6r–15r. Select a folio number or a French word to inspect the scan.

| Month and sign | Folios | Voynich | W.262 | W.269 |
|---|---|---|---|---|
| March · Pisces | [f70v2](https://collections.library.yale.edu/iiif/2/1006200/full/full/0/default.jpg) | <code>mars</code> | [mars](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000009_sap.jpg) | [mars](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000013_sap.jpg) |
| April · Aries | [f70v1](https://collections.library.yale.edu/iiif/2/1006201/full/full/0/default.jpg) · [f71r](https://collections.library.yale.edu/iiif/2/1006202/full/full/0/default.jpg) | <code>aberil</code> | [avril](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000011_sap.jpg) | [avril](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000015_sap.jpg) |
| May · Taurus | [f71v](https://collections.library.yale.edu/iiif/2/1006203/full/full/0/default.jpg) · [f72r1](https://collections.library.yale.edu/iiif/2/1006203/full/full/0/default.jpg) | <code>may</code> | [may](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000013_sap.jpg) | [may](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000017_sap.jpg) |
| June · Gemini | [f72r2](https://collections.library.yale.edu/iiif/2/1006203/full/full/0/default.jpg) | <code>jong</code> | [juing?](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000015_sap.jpg) | [juing](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000019_sap.jpg) |
| July · Cancer | [f72r3](https://collections.library.yale.edu/iiif/2/1006203/full/full/0/default.jpg) | <code>iollet</code> | [juillet?](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000017_sap.jpg) | [juillet](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000021_sap.jpg) |
| August · Leo | [f72v3](https://collections.library.yale.edu/iiif/2/1006204/full/full/0/default.jpg) | <code>augst</code> | [aoust](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000019_sap.jpg) | [aoust](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000023_sap.jpg) |
| September · Virgo | [f72v2](https://collections.library.yale.edu/iiif/2/1006204/full/full/0/default.jpg) | <code>septe[m]b[re]</code> | [septembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000021_sap.jpg) | [septembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000025_sap.jpg) |
| October · Libra | [f72v1](https://collections.library.yale.edu/iiif/2/1006205/full/full/0/default.jpg) | <code>octe[m]bre</code> | [octembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000023_sap.jpg) | [octobre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000027_sap.jpg) |
| November · Scorpio | [f73r](https://collections.library.yale.edu/iiif/2/1006206/full/full/0/default.jpg) | <code>nove[m]bre</code> | [novembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000025_sap.jpg) | [novembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000029_sap.jpg) |
| December · Sagittarius | [f73v](https://collections.library.yale.edu/iiif/2/1006207/full/full/0/default.jpg) | <code>decebre</code> | [decembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/sap/W262_000027_sap.jpg) | [decembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W269/data/W.269/sap/W269_000031_sap.jpg) |

The Voynich readings follow [René Zandbergen’s table](https://www.voynich.nu/writing.html#zodiac). Brackets mark supplied letters. For September we also tentatively supply a final e. We use lowercase and modern i/j and u/v conventions for the Books of Hours. Question marks flag letters obscured by glare on the gold.

**October.** The reading octe[m]bre on f72v1 has a full counterpart in W.262, folio 10r, octembre. W.269, folio 13r, reads octobre. The first example supports the expansion. The [Trésor de la langue française](https://www.cnrtl.fr/etymologie/octobre) records octembre from the thirteenth to the fifteenth century.

**June and August.** The outer scale of a [fourteenth-century French astrolabe](https://brunelleschi.imss.fi.it/galileopalazzostrozzi/object/AnonymousFrenchGearedAstrolabeZoom.html) reads jong, a [parallel noted in 2012](https://voynichanalysis.wordpress.com/2012/03/25/about-month-names/). W.269 reads juing. The Anglo-Norman Dictionary gives [joing and jung](https://anglo-norman.net/entry/juin_1) as well as [augst](https://anglo-norman.net/entry/august). Related forms thus circulated beyond continental France. Both calendars read avril, leaving the two Voynich occurrences of aberil without an exact match here.

### Which month goes with each sign?

In two books of hours from Bruges, [W.196](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W196_tei.xml) and [W.197](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W197_tei.xml), the Walters catalogue assigns Pisces to February, Aries to March and Taurus to April. The Voynich annotations give March, April and May respectively. The one-month difference holds through Sagittarius. The ten signs form a single sequence. We counted the paired diagrams for Aries and Taurus once per sign.

<a id="mons-tournai"></a>

### Mons and Tournai in the fifteenth century

The museum links the calendar of [W.267](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W267_tei.xml) from Hainaut (c. 1450–1460) to Mons through local feasts, including that of St Waltrude, patron saint of Mons. The catalogue tentatively assigns [W.263](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W263_tei.xml) (c. 1440–1450) to Tournai. Its calendar includes feasts associated with the dioceses of Tournai and Cambrai. Both cities are in present-day Belgium. The feasts alone cannot locate the workshops.

| Month | Voynich | Mons · W.267 | Tournai (?) · W.263 |
|---|---|---|---|
| March | mars | [mars](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000400_sap.jpg) | [mars](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000011_sap.jpg) |
| April | aberil | [avril](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000014_sap.jpg) | [avril](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000012_sap.jpg) |
| May | may | [may](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000016_sap.jpg) | [may](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000013_sap.jpg) |
| June | jong | [juing](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000018_sap.jpg) | [juing](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000014_sap.jpg) |
| July | iollet | [jullet](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000020_sap.jpg) | [jullet](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000015_sap.jpg) |
| August | augst | [aoust](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000022_sap.jpg) | [aoust](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000016_sap.jpg) |
| September | septe[m]b[re] | [septembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000024_sap.jpg) | […](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000017_sap.jpg) |
| October | octe[m]bre | [octembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000026_sap.jpg) | [octobre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000018_sap.jpg) |
| November | nove[m]bre | [novembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000028_sap.jpg) | [novembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000019_sap.jpg) |
| December | decebre | [decembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W267/data/W.267/sap/W267_000030_sap.jpg) | [decembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W263/data/W.263/sap/W263_000020_sap.jpg) |

The September heading in W.263 is too faint to read confidently. The ellipsis marks that gap. Links in both tables open the corresponding scans.

June and July read juing and jullet in both calendars. The proposed Voynich readings jong and iollet differ from these forms. We checked selected months in a third manuscript, [W.277](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W277_tei.xml) (c. 1480, possibly Tournai). June on folio 9r appears to read [jung](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W277/data/W.277/sap/W277_000023_sap.jpg). October on 13r reads [octembre](https://www.thedigitalwalters.org/Data/WaltersManuscripts/W277/data/W.277/sap/W277_000031_sap.jpg). Even the two books tentatively linked to Tournai thus differ in their spelling of October.

**Region and date.** The annotations fit northern French writing traditions. Picardy and the neighbouring [County of Hainaut](https://en.wikipedia.org/wiki/County_of_Hainaut), then part of the Holy Roman Empire, merit comparison. The Use of Amiens identifies the liturgical practice of the Book of Hours. It cannot locate the Voynich annotator. The spelling octembre occurs in Amiens and in the calendar for Mons. It cannot distinguish Picardy from Hainaut.

Zandbergen attributes the month names to a later hand. The [radiocarbon interval of 1404–1438](https://www.voynich.nu/origin.html#creation) applies to the parchment. A fifteenth-century date for the annotations is possible, but later dates remain open. [Evidence from Prague](https://www.voynich.nu/history.html) dates to the early seventeenth century. No documented route leads from the Low Countries to Prague. The language of the main text remains unknown.

### Can the zodiac determine the timing of a treatment?

On the Cancer diagram f72r3, seven outer labels, three middle labels and no inner labels contain `aiin`. Label length also varies by ring.

Testing a calendar of treatments requires a link between a particular entry, procedure and date. We have yet to find one.

### Baths, recipes and timing in medieval medicine

In Aldobrandino of Siena’s Régime du corps, the [chapter on cupping](https://archive.org/details/b24866854/page/n126/mode/1up) specifies who should bathe beforehand and recommends cupping at the full moon. The same work includes [a recipe with ingredient proportions](https://archive.org/details/b24866854/page/n147/mode/1up) and [a seasonal calendar based on zodiac signs](https://archive.org/details/b24866854/page/n148/mode/1up). The links refer to the 1911 edition. In [Wellcome MS.626](https://wellcomecollection.org/works/s3rkhn4x), produced in French Flanders or Picardy around 1470, recipes follow an illustrated guide to medicinal substances. Readers added recipes in blank spaces. Both works offer historical parallels for the combination of subjects in the Voynich manuscript. Links between individual illustrations and prescriptions remain unverified.

<a id="update467"></a>

<a id="baths"></a>

## Baths and treatment methods

We inspected both sides of folios 75–84. Nineteen of the twenty sides have drawings. Folio 76r contains text only. We examined eight outer bands, four possible links to the centre and twelve details on the foldout. Several crops overlap, so the 24 views do not constitute independent observations.

<a id="water537"></a>

### Where the streams reach the bathers

On f75v ten streams reach the heads of ten figures. On f84r seven outlets hang above twelve figures. Several people raise their hands towards the water. Outlet counts do not consistently predict the number of bathers.

The upper middle rosette on f85v–f86r shares a detail with f84r. A scale pattern narrows at intervals. Lines fan out from each narrow point, with labels in the spaces between. On the foldout the lines lead to starry sectors. This resemblance does not establish a link between a particular treatment and a star or date.

### Connections between pools

On f78r two upper branches meet above a pool. A blue band below the last cylinder touches the outline of a shoulder. A line runs from the pool to a second group. On f78v a band reaches the edge of a pool. On f81r it connects two pools. These drawings do not establish which way the water flowed or the order in which a person visited the baths.

### Immersion, directed streams and rinsing

On f79r a stream falls from an outlet beneath a bowl towards a green pool. A bather might have gone up to rinse or started above and gone down. There are no stairs and we cannot trace one person across both bowls. Different people may have used them.

In [Montagnana’s prescription 304](https://archive.org/details/bub_gb_J610q6q8nE0C/page/n113/mode/1up), after bathing and resting the patient immersed his leg in a mixture of one third water and two thirds mud. The leg was washed with clean hot bath water and dried. [Rule 12](https://archive.org/details/bub_gb_J610q6q8nE0C/page/n111/mode/1up) describes a therapeutic stream aimed at the head. On f75v streams reach people’s heads while they are standing in water.

On f78r and f81r both connected pools are green. On f84v both are blue. Colour alone cannot establish salinity, temperature or the presence of a medicine. [Savonarola, 1498, f. 134r](https://archive.org/details/4213406/page/n270/mode/1up) describes clear water turning green after about two days.

[Bathing in the Voynich manuscript](https://astra-voynich.burblingblock8.chatgpt.site/baths.html)


### Six labels and three paragraphs on f77r

We tested whether the six labels under the arch correspond to the three paragraphs on the same page.

![Six labels beneath the arch on f77r](../../docs/f77r/header.jpg)

Only one label, `otedy`, recurs verbatim in the body text. It opens line 25. The paragraphs give no clear basis for dividing six labels into three pairs.

| Paragraph lines | Lines containing `qotedy` | Immediately after `qokeedy` |
|---|---|---|
| 9–24 | 10, 14, 20 | 14 |
| 25–37 | 27, 31, 31 | 27 |
| 38–48 | 41, 42, 43 | 42 |

Each paragraph has three instances of `qotedy`. Line 31 contains two consecutive occurrences. Removing initial q and collapsing runs of e gives counts of 10, 7 and 4. The equal counts depend on the exact spelling.

Avicenna describes pouring water on a person and wetting the bathhouse floor to generate steam. To distinguish these actions in a drawing we would need to see where the water lands. The shape of the streams on f77r alone cannot identify the procedure.

### Labels that recur on other folios

Both transcriptions read `otedy` at f77r.3 and f84r.8. On f75v the word belongs to a separate group of labels (f75v.54). It is absent from the labels by the bathers’ heads (f75v.18–37). The proposed meaning “stream” remains unconfirmed.

Both transcribers read `otoly` at f75v.37 and f84r.11. Both scenes show water coming from several outlets. We cannot yet identify the feature named by the label.

At f84r.6 ZL reads `doiir` and IT reads `doiis`. At f84r.7 the transcriptions disagree on the boundary between `ol` and `shy`. We keep the readings separate.

**`shedy qotain oteedy`**. On f79r.41 in the bathing section and f108v.30 in a starred entry, Hands 2 and 3 wrote the same three words. Outside this triple the entries share no adjacent pairs. The match does not identify a remedy used in the bath. [f79r / f108v](https://astra-voynich.burblingblock8.chatgpt.site/studies/568.html)

### Bathing scenes, transcriptions and calculations

[Drawings and all lines of f77r](467.md) · [Tables and code](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/467)

[Compare the scans](https://astra-voynich.burblingblock8.chatgpt.site/537.html) · [Glossary](https://astra-voynich.burblingblock8.chatgpt.site/lexicon.html#g0)

<a id="compilation"></a>

## Compilation and copying errors

### Did the scribes share an exemplar?

ASTRA proposes that scribes compiled separate materials and encoded entries as they worked. An alternative is that they copied an existing book.

Copying a finished book could preserve long sequences of rare details in the same order, including shared omissions. Compiling notes under common instructions could preserve short labels while the surrounding details change order. A test must specify these features in advance and compare them on other bifolia while accounting for hand, section and entry length.

Lines f81r.15 and f108r.38 share three consecutive words. In both transcriptions this is the only such match between f81r and the third hand in quire 20. On f84r.13 only the last of the three words recurs in the same relative position. Such a short match fits both models and cannot establish whether a common original existed.

[Check the match in both transcriptions](../../experiments/compilation/)

<a id="pavia"></a>

### Do medical entries repeat their openings?

In the [Pavia collection H.II.16](pavia.md) a consultation on failing eyesight begins twice. The first version breaks off and the second continues. We tested a necessary condition for such a literal repeat in the Voynich manuscript. Do the first three words of a paragraph recur in order anywhere in another paragraph, even on the same page?

Of 772 marked openings in IT 2a, 757 were eligible. In ZL 3b, 529 of 736 qualified. We excluded triples with uncertain boundaries or readings. **None of the eligible openings recurred.** Inside paragraphs, 134 distinct triples in IT and 90 in ZL recurred across paragraphs. Treating every uncertain space as a word boundary raised the eligible ZL count to 648, again with no matches.

For comparison we calculated how many matches to expect if one triple were drawn uniformly after the first word of each qualifying paragraph. Under strict criteria 751 IT and 527 ZL paragraphs allowed this choice. The expected counts were 5.58 and 3.71 respectively. The comparison does not account for distinctive opening vocabulary or position within the line. Both transcriptions represent the same manuscript.

Skipping the first word on f89v2.7 gives `sheol s aiin`, also found on f89r2.25. ZL marks the space in `s,aiin` as uncertain in the first passage. The following words differ, `koiin` and `qocheey`. No six-word opening matched even allowing one substitution. Long repeats are rare throughout, so the test cannot distinguish a common exemplar from independent compilation.

[Code, selection criteria and match tables](../../experiments/pavia/)

### Errors in a shared table

**Copying errors.** A separate experiment started with known pairs of qualities in 299 entries from Avicenna. We simulated three copies of a table. In one scenario individual signs changed independently. In the other each copy retained its own systematic error. We inferred opposite pairs separately in samples of 161 and 138 entries, selecting the pairing with the lowest frequency-adjusted co-occurrence. We counted how often both samples produced the same incorrect scheme.

With similar overall rates of alteration, about a quarter of the signs, the two samples yielded the same incorrect scheme in **5 of 5,000 trials** with independent slips and **1,653 of 5,000** with persistent errors in the copies. These rates are 0.10% and 33.06%, respectively.

An error in a shared exemplar can survive a check across two groups of records. This is why the origins of the copies matter. The experiment does not establish that the Voynich scribes used such tables. The error rate in the manuscript remains unknown.

[Simulation code, inputs and assumptions](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/275)

[How the ASTRA hypothesis changed](logic.md#ideas467)

<a id="checks"></a>

## Tests of individual hypotheses

<a id="hands"></a>

**[Five hands](appendix.md#hands)** · Comparison of five hands found no scribe who consistently set the pattern for the others.

<a id="copies"></a>

**[Related copies](appendix.md#copies)** · Similarities between entries do not establish who copied whom.

<a id="errors"></a>

**[Table errors](appendix.md#errors)** · In the simulation, a single error in a shared table recurred across many entries.

<a id="trial"></a>

**[Testing a key](appendix.md#trial)** · Testing candidate keys yielded matches but no verified reading.

<a id="selection"></a>

**[Pair selection](appendix.md#selection)** · On f17v, including line starts changed the match count from 82 out of 82 to 82 out of 107.

<a id="canon"></a>

**[Sampling the Canon](appendix.md#canon)** · The two samples from Avicenna’s Canon used different rules for selecting formulas.

<a id="conclusions"></a>

## Conclusions

**What we can recover.** Adjacent signs help locate spaces, some word openings mark paragraph boundaries, and word order is partly predictable across hands. These features allow comparison of entries even when their meanings remain unknown.

**What remains hypothetical.** Repetitions on f89v2 and f77r are consistent with an illustrated reference work. They do not distinguish medical instructions from other types of entries. Comparison with Avicenna failed to confirm the proposed properties and degrees.

**Limitations.** Some hypotheses arose from the same folios used to test them. Reexamining those folios offers no independent confirmation. Local patterns cannot distinguish encryption from rule-based text generation.

<a id="sources"></a>

## Sources and data

### Manuscript and historical documents

- [Beinecke MS 408, Yale University](https://collections.library.yale.edu/catalog/2002046). Compare the lines on [f80r](https://collections.library.yale.edu/iiif/2/1006218/full/full/0/default.jpg) and [f103v](https://collections.library.yale.edu/iiif/2/1006255/full/full/0/default.jpg).
- [Marci’s letter to Kircher](https://www.voynich.nu/letters.html#mm65) reports a purchase. The [shipping record](https://www.voynich.nu/sources.html#wide) concerns a consignment of books. These documents do not establish that it included MS 408.
- [Avicenna, Canon of Medicine, OpenITI](https://github.com/OpenITI/0450AH/tree/master/data/0428IbnSina/0428IbnSina.QanunFiTibb). The comparison of properties used lines 9048–19629 of the [digital text](https://github.com/OpenITI/0450AH/blob/master/data/0428IbnSina/0428IbnSina.QanunFiTibb/0428IbnSina.QanunFiTibb.Shamela0010706-ara1.completed).

### Transcriptions and scholarship

- [IT 2a and ZL 3b](https://www.voynich.nu/transcr.html), [Lisa Fagin Davis’s attribution of hands](https://www.voynich.nu/writing.html#davis) and [folio f17v](https://www.voynich.nu/q03/index.html#f17v). The [ASTRA data register](../../data/README.md) lists versions and credits.
- [The Getty Museum](https://www.getty.edu/art/exhibitions/making/) describes manuscript production. [Stefan Guzy](https://ceur-ws.org/Vol-3313/paper16.pdf) examines records of the 1599 transaction.
- [Montemurro and Zanette](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0066344) study word distribution, [Sterneck, Polish and Bowern](https://arxiv.org/abs/2107.02858) compare page clusters and [Timm](https://arxiv.org/abs/1407.6639) examines copying of similar forms.

[Tables and calculations](../../experiments/422-432/) · [Detailed tests and provenance](appendix.md) · [Project archive](stages.md)

---

Fictional illustration · [Chapter III. On version control](../../stories/startup.md#ch3)
