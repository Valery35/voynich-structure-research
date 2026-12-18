# How the Voynich manuscript is organized

<a id="findings"></a>

**ASTRA · Research report covering stages 1–432**

[Read on the website](https://astra-voynich.burblingblock8.chatgpt.site/report) · [Русский · 1–432](../ru/astra-1.md)

[Introduction](#intro) · [Notation](#terms) · [Reading the statistics](#stats) · [Materials and methods](#methods) · [Results](#results) · [Conclusions](#conclusions) · [Sources](#sources)



## Report supplement · Stages 433–467

### 433–437 · Links between sections

Both transcriptions place `otaiin otain` on zodiac diagram f72r1.9, in the bathing section on f78v.31 and in the final quire on f106v.29. No triple spans all three in this test. The unfolded sheet joining f78v and f81r shows connections between pools. The sequence of procedures remains unknown.

### 438–452 · Calendar

Twelve diagrams preserve ten distinct month names. April and May occur twice each. The contents of missing folio 74 remain unknown. On the Cancer diagram f72r3, seven outer labels, three middle labels and no inner labels contain `aiin`. Label length also varies by ring.

### 453–464 · Proposed quantities

In two passages after `qokeey`, the count of i strokes plus the selected o totals three. Other bifolios showed no excess over chance. Only two marked paragraphs in quire 20 begin with `qokeey`. The reading “take” and the proposed dosage units remain hypothetical.

### 465–467 · Three paragraphs on f77r

Each paragraph on f77r contains `qotedy` three times. Once in each paragraph it follows `qokeedy`. Both readings preserve this pattern. The meaning of the words remains open.

**[How the ASTRA hypothesis changed](logic.md#ideas467)**

How can we distinguish a scribal habit from a mistake in a shared table? Do the strokes count objects, specify doses or grade properties?

If a substitution follows one scribe across sections, we first test personal habit. If several hands share it on the same group of bifolios, we test a common exemplar. Numerical readings need external checks. We compare an index with picture order, a count with visible parts and a dose with proportions in recurring recipes. The function of these entries remains uncertain.

[Six labels and three paragraphs on f77r](467.md)


<a id="intro"></a>

## 1. Introduction

On the back of folio 89, a short label appears beneath a plant drawing. The scribe repeats it as the second word of the text below that row of drawings. Could such repetitions tell us which illustration each paragraph describes? If several plants share a common description format, could we locate the fields for their properties and quantities?

**ASTRA proposes that several scribes compiled an illustrated working book.** A drawing helped readers find an object, a label identified it, and recurring parts of an entry let them compare its properties with those of other objects. The book might also have served as a teaching aid. To test this interpretation, we asked which features persisted across pages and scribal hands.

We began with questions for which we knew the answers. We removed spaces, swapped adjacent words and masked individual signs, then measured how often we could recover the original transcription. Next we examined questions without an answer key. We looked for links between labels and paragraphs, tested a proposed numerical scale and compared the order of descriptions with a medical reference work by Avicenna.

**Main finding.** Knowing how one scribe wrote helps predict some choices by another. This is most evident in the order of adjacent words and the way paragraphs begin. The patterns have yet to yield reliable readings of properties or numerical values.

<a id="compilation"></a>

### How to distinguish two ways of making the book

Hypothesis updated after stage 432. We propose that the scribes compiled and encoded separate materials as they arranged each page. No single text preceded the whole book. Individual entries could still share an exemplar.

Copying a finished book could preserve long sequences of rare details in the same order, including shared omissions. Compiling notes under common instructions could preserve short labels while the surrounding details change order. A test must specify these features in advance and compare them on other bifolia while accounting for hand, section and entry length.

Example from stages 436–437. Lines f81r.15 and f108r.38 share three consecutive words. In both transcriptions this is the only such match between f81r and the third hand in quire 20. On f84r.13 only the last of the three words recurs in the same relative position. Such a short match fits both models and cannot establish whether a common original existed.

[Check the match in both transcriptions](../../experiments/compilation/)

<a id="terms"></a>

## 2. Notation and terminology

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

<a id="stats"></a>

### Reading the statistics

**Precision** is the fraction of proposed matches that are correct. **Recall** is the fraction of known cases found. A rule that finds 180 genuine beginnings and flags 15 additional lines has precision 180 / 195. With 652 known beginnings, its recall is 180 / 652. **F1** is their harmonic mean. A low value for either measure brings it down.

A **randomized control** repeats a calculation after shuffling the data. The fraction of permutations giving a result at least as strong as the observed one estimates the p-value. It does not give the probability that a hypothesis is true. **Loss in bits** increases when a model assigns less probability to the outcome that actually occurs. On the same examples, lower loss is better.

<a id="methods"></a>

## 3. Materials and methods

### 3.1. Separating shared conventions from local patterns

We used [manuscript images](https://collections.library.yale.edu/catalog/2002046), the [IT 2a](https://www.voynich.nu/data/IT2a-n.txt) and [ZL 3b](https://www.voynich.nu/data/ZL3b-n.txt) transcriptions and [hand attributions](https://www.voynich.nu/writing.html#davis). Each question required a different sample. Boundary tests needed continuous text, paragraph comparisons needed consistent markup, and matches to illustrations required legible labels.

For prediction tests we separated the data used to estimate frequencies from the test material. Both leaves of a sheet, including their reverse sides, stayed together. For tests across hands we estimated frequencies from a different scribe. Individual case studies report the relevant positions, including disagreements between IT and ZL. Agreement means two readers transcribed the same artifact alike.

### 3.2. Recovering spaces and word order

1. **Spaces.** We removed separators. At each position one model estimated the likelihood of a boundary from preceding signs and a second model used following signs. We compared the recovered spaces with the transcription, counting extra spaces, missing spaces and entire passages with no boundary errors.
2. **Paragraphs.** In 652 paragraphs with matching boundaries we flagged lines whose first word began with pch- or pol-. How often did a flagged line open a paragraph? How many of all paragraph openings did this find?
3. **Order.** We divided continuous runs in long lines into groups of eight words. We swapped positions 2 and 3, 4 and 5, and 6 and 7 in separate trials, excluding identical words. For each arrangement we examined the three affected joins. From another hand we counted how often each final sign occurred next to the following initial sign. We added 0.5 to each count so an unseen pair would not bring the score to zero. We multiplied the three values and selected the higher scoring order.
4. **Control.** For each of the eight positions we shuffled words between groups from the same hand and sheet. This preserved word frequencies by position while disrupting adjacency. We repeated the procedure 500 times. This tests the contribution of neighboring words. Grammar, thematic repetition and copying habits could all contribute.

### 3.3. Testing what repetitions might mean

**Illustrations and entries.** We compared each legible label with whole words in running text on the same panel. Matches requiring an omitted sign counted separately. Across sections we looked for sets of at least three shared forms and compared their number with the count after shuffling words.

**Numbers and properties.** We assigned provisional levels by counting i signs before n, then checked whether readings survived a change of transcription. For an external comparison we used Book II of Avicenna’s *Canon of Medicine*. First we tested whether frequency and position would reveal known headings. Next we tested eight ways to map two pairs of manuscript forms to four medicinal qualities. Success required improved predictions of a masked degree on another sheet.

**Copying errors.** A separate experiment started with known pairs of qualities in 299 entries from Avicenna. We simulated three copies of a table. In one scenario individual signs changed independently. In the other each copy retained its own systematic error. We inferred opposite pairs separately in samples of 161 and 138 entries, selecting the pairing with the lowest frequency-adjusted co-occurrence. We counted how often both samples produced the same incorrect scheme.

<a id="results"></a>

## 4. Results

### 4.1. Missing spaces and paragraph openings

The model recovered **25,864 of 29,166 spaces (88.7%)**. It missed 3,302 boundaries and inserted 2,648 extra spaces. Of the spaces it supplied, 90.7% matched the transcription. Among passages at least 20 signs long, only **29.1%** had every boundary correct. Errors can accumulate even when individual predictions are accurate.

In IT, 180 of 195 lines beginning with pch- or pol- open a paragraph. The rule has 92.3% precision and finds 180 of 652 openings, or 27.6%. The other 472 paragraphs begin differently. In ZL, 159 of 173 flagged lines open paragraphs.

[Boundary experiment](https://github.com/Valery35/voynich-structure-research/blob/main/research/en/01-prediction.md) · [Openings by hand](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/429/control.tsv)

### 4.2. Word order across hands

| Training → test hand | IT | ZL | Mean after shuffling, IT / ZL |
|---|---:|---:|---:|
| Hand 2 → 3 | 71.96% | 70.84% | 50.86 / 50.65% |
| Hand 3 → 2 | 71.13% | 69.32% | 50.79 / 50.75% |
| Hand 1 → 3 | 69.07% | 65.49% | 50.61 / 50.37% |
| Hand 3 → 1 | 63.01% | 59.60% | 50.65 / 50.73% |

**Where 71.96% comes from.** On seven sheets attributed to Hand 3, the Hand 2 model preferred the manuscript order 1,619 times and the swap 451 times. It gave equal scores 589 times. Awarding half a point for each tie gives (1,619 + 589 / 2) / 2,659 = 71.96%. Several swaps could come from one line, so the 2,659 comparisons are not independent observations.

**When the two orders score equally.** Line f80r.45 reads `shedy qokan chedy qotain`. Swapping qokan and qotain preserves every join because both words start with q and end with n. Distinguishing them requires evidence about their interiors. Equal scores tell us nothing about whether they mean the same thing.

[Correct choices, errors and ties](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/422/order.tsv) · [Control with 500 permutations](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/422/positions.tsv)

### 4.3. Linking a drawing to the text

We checked 16 label positions against 12 lines in three paragraphs on f89v2. IT has 15 fully legible labels and ZL has 14. Both transcriptions yield the same single exact match.

| Label position | Running text | Result |
|---|---|---|
| 5, sheol | Line 7, kosar sheol … | Exact match at the second word |
| 6, chokam | Line 10, … daiin chkam | One o is missing in the text |

We can identify the repeated label. This occurrence alone cannot tell us whether sheol names a plant, part of it or a product derived from it.

A wider search across 58 label series and 652 paragraphs found **10 matching sets across hands**. Shuffling words yielded an average of 11.95. Sets of this size give us no reliable way to assign recipes to drawings.

[Yale image](https://collections.library.yale.edu/iiif/2/1006234/full/full/0/default.jpg) · [All 16 positions](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/432/panel_check.tsv) · [Shuffled comparison](https://github.com/Valery35/voynich-structure-research/blob/main/results/265-283/280-tests.tsv)

### 4.4. A plant entry and its proposed numbers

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

### 4.5. Comparison with Avicenna

After we removed the drug names, the heading “Essence” stood out in initial position in 594 of 789 entries of the *Canon*. “Nature” opened the second segment in 212 of 729 entries with a continuation. Randomizing internal segments gave a mean of 70.5. Position can recover headings in a known reference book.

In the manuscript the most frequent second-line openings differ across Hands 1, 2 and 3, respectively dsh-, ytc- and ych-. The comparison has a limitation. A physical line break may fall within a single topic.

Using 121 manuscript passages and 88 formulas from Avicenna, we tested whether al/ar and ch/sh might represent heat, cold, dryness and moisture. Approximately 94% of 2,000 random permutations matched or exceeded the observed fit. On held-out sheets the average loss rose from 1.132 to 1.237 bits per example. The proposed meanings made degree predictions worse.

[Four qualities](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/421) · [Order of headings](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/429/order.tsv)

### 4.6. How a copying error recurs

With similar overall rates of alteration, about a quarter of the signs, the two samples yielded the same incorrect scheme in **5 of 5,000 trials** with independent slips and **1,653 of 5,000** with persistent errors in the copies. These rates are 0.10% and 33.06%, respectively.

An error in a shared exemplar can survive a check across two groups of records. This is why the origins of the copies matter. The experiment does not establish that the Voynich scribes used such tables. The error rate in the manuscript remains unknown.

[Simulation code, inputs and assumptions](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/275)

<a id="conclusions"></a>

## 5. Conclusions

### Established patterns

1. **Scribes share local sign conventions.** A model trained on one hand recognizes another hand’s word order more often than in shuffled material. This finding alone cannot identify the language or distinguish encryption from rule-based generation.
2. **The first word helps locate some entry openings.** This offers a way to find comparable paragraphs. Most openings require other evidence. A line ending alone does not establish an entry boundary.
3. **There is a specific link between a label and running text.** On f89v2, sheol recurs. Across the manuscript, shared sets of forms have yet to connect recipes reliably to illustrations.

### Working hypotheses and limitations

4. **The numerical hypothesis yields testable readings.** Levels I–IV remain provisional. On f96r we can pinpoint the ending that changes the reading. The comparison with Avicenna did not identify properties or degrees.
5. **The reference-book interpretation remains ASTRA’s working hypothesis.** We can reconstruct parts of the written structure and index parallel passages. These data do not establish the book’s purpose, how the scribes learned, what individual words mean or why hands differ.

### Checking the results

[Tables for stages 422–432](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/422-432) · [Earlier data and code](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/review) · [Sources](#sources)

Stage numbers record the sequence of the research. We used some of the same leaves to develop and refine several hypotheses. Revisiting a selected example does not count as independent confirmation.

## Appendices

<details>
<summary>A. Folio studies, comparisons across hands and worked examples</summary>

<a id="result-1"></a>

### A.1. How scribes divided the text into entries

IT and ZL agree on the boundaries of 652 complete paragraphs. We compared the first word of each opening line with the first words of subsequent lines.

| Hand | Paragraphs | IT openings with pch- or pol- | Internal lines with the same feature |
|---|---:|---:|---:|
| 1 | 206 | 34 | 0 |
| 2 | 138 | 50 | 14 |
| 3 | 267 | 91 | 1 |
| 4 | 25 | 0 | 0 |
| 5 | 16 | 5 | 0 |
| Total | 652 | 180 | 15 |

The rule finds 180 of 652 beginnings (27.6%) with 92.3% precision in IT. In ZL, 159 of 173 flagged lines begin paragraphs. Hand 2 accounts for 14 of the 15 exceptions in IT. The rule flags no lines in Hand 4.

The initial p alone is also informative. Of the other lines starting with p in IT, 115 out of 129 begin paragraphs. We have little reason to translate pch- and pol- as two different headings.

### Where does an entry end?

All 16 eligible IT lines ending in a separate lol continue into another line of the same paragraph. In the IT sample, qokam occurs at line end in 21 of 25 instances. The right margin alone cannot tell us where to close an entry.

Of 66 stars on four pages, only one is distinctly smaller. The center color changes in 60 of 61 recorded transitions. The colors clearly alternate. The proposed distinction between main entries and subentries by star size lacks support.

**A local rule.** On f112v, lines 15, 20 and 27 open with pcho and contain olkeedy. Outside that sheet there were no matches among 30 such openings in ZL or 34 in IT. A convincing pattern can be confined to a single page.

[Stage 340](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/340/report.md) · [Stages 428, 429 and 432](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/422-432)

<a id="result-2"></a>

### A.2. What one hand can predict about another

**Spaces.** Using signs on both sides of each position on held-out sheets, the model missed 3,302 transcribed boundaries and added 2,648 extra ones. Precision was 90.7% and recall 88.7%. The transcriber’s judgment serves as the reference.

**Order.** We compared the order in long lines with an adjacent swap. The model knew only the frequencies of joins between final and initial signs in a different hand. Test sheets were excluded from training. Ties earned half a point.

| Training → test hand | IT | ZL | Mean after shuffling, IT / ZL |
|---|---:|---:|---:|
| Hand 2 → 3 | 71.96% | 70.84% | 50.86 / 50.65% |
| Hand 3 → 2 | 71.13% | 69.32% | 50.79 / 50.75% |
| Hand 1 → 3 | 69.07% | 65.49% | 50.61 / 50.37% |
| Hand 3 → 1 | 63.01% | 59.60% | 50.65 / 50.73% |

Line f80r.45 reads `shedy qokan chedy qotain` and f103v.25 reads `olkeeey qokan oteedy qotain`. The model prefers the recorded order over swapping the two middle words. Swapping qokan and qotain leaves the score unchanged because both start with q and end with n.

A limited prediction is also possible when the only candidates are or, okar and otar. Before aiin, or is more frequent. Before a word starting with q, a longer form is favored. This predicts length correctly in 70 of 77 selected IT cases and 43 of 44 ZL cases. The rule abstains elsewhere. We selected it on the same material (stages 423–424).

### How much do neighboring signs reveal?

Given the location of one masked compound sign, its two neighbors recovered 67.85% of signs in IT and 68.99% in ZL. On the high-confidence subset, roughly one position in six, accuracy reached 98.67% and 98.90%. Removing predictable signs revealed no excess of long matches over the randomized control.

With word boundaries known and each sign assigned a fixed code, **21 codes are necessary and sufficient** to distinguish 7,568 spellings. For each of the 210 pairs among 21 selected units, two spellings differ only by that pair in one position. Merging any two of these units loses a distinction. This bound applies to the chosen representation. The size of the original alphabet remains unknown.

[Boundary experiment](https://github.com/Valery35/voynich-structure-research/blob/main/research/en/01-prediction.md) · [Stages 422–426](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/422-432) · [Distinguishing pairs](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/422-432/426/witness.tsv)

<a id="result-3"></a>

### A.3. Reconstructing a plant entry

**f96r · recto of folio 96 · Hand 1 · 13 lines**

<img src="../../experiments/378/f96r.jpg" alt="Plant with a drooping tip on f96r" style="float:right;width:34%;margin:0 0 8px 18px">

A drooping tip, eight green rosettes and swellings on underground axes help locate the drawing. The roots resemble a peony’s and the leaves a lupin’s. Neither candidate explains the whole drawing.

The entry begins with tor. Line 1 contains `cpheol cpheor`. We chose the rare cpheor as a search term. It also occurs in the label at f88v.3 and in running text at f105v.16. The plant’s name remains unknown.

Line 5 contains `daiin chodaiin`. Separating d and chod from the common ending aiin suggests two properties of the same degree. Splitting the second form into cho and daiin allows it to qualify the first. Even the number of fields depends on where we draw the boundary.

<div style="clear:both"></div>

### All six proposed numerical positions

The trial scale maps an to I, ain to II, aiin to III and aiiin to IV. The Roman numerals express our interpretation. The original counting system remains unknown.

| Line | IT | ZL | Proposed degrees IT / ZL |
|---|---|---|---|
| 3 | toaiin | toaiin | III / III |
| 5 | daiin | daiin | III / III |
| 5 | chodaiin | chodaiin | III / III |
| 8 | daiin | daiin | III / III |
| 11 | aiin | aiin | III / III |
| 12 | cheodain | cheodaiin | II / III |

One stroke changes the last reading. Agreement in the first five positions supports the transcription. This leaf offers no independent measure to establish III.

Two pairs lead to folio 100. In line 5, qokeol okol matches f100v.17. In line 6, chol cholody matches f100r.26. These are exact locations for comparison.

[Entry and image credit · Yale MS 408, image 1006244](https://github.com/Valery35/voynich-structure-research/blob/main/research/en/logic.md) · [30 illustrated entries](https://astra-voynich.burblingblock8.chatgpt.site/cards.html)

<a id="result-4"></a>

### A.4. How labels relate to running text

On the second panel of the verso of folio 89, we compared all 16 label positions with 12 lines in three paragraphs. IT has 15 fully readable labels and ZL has 14. Only one label recurs in full in both readings.

| Label position | Running text | Result |
|---|---|---|
| 5, sheol | Line 7, kosar sheol … | Exact match at the second word |
| 6, chokam | Line 10, … daiin chkam | One o is missing in the text |

The recurrence of sheol was already known. Stage 432 established that it is the only exact match among the legible labels on the panel. Linking chokam with chkam requires allowing a difference. The word kosar occurs once in the running text examined, too little to justify the translation “essence.”

### What recurs across hands?

In Hand 2, okaiin ends f75r.45 and the next line begins qokey qokedy sheol. In Hand 3, okaiin appears at f106r.5, followed in line 7 by ychedy qokam sheol. Their order agrees. In the illustrated section, okaiin and sheol label separate drawings at f88v.14 and f89v2.5. The proposed sequence “raw material → product” needs further evidence, such as a recognizable depiction of processing.

### Testing a proposed system of references

Of 30 selected label forms, 28 occur in Quire 20. Common words can recur across sections without linking individual entries. We therefore looked for sets of at least three shared forms between 58 label series and 652 paragraphs.

There were **10 cross-hand links against a shuffled mean of 11.95**. In the 248 paragraphs of Quire 20 we found no exact recurrences of the 18 single-word vessel labels. The catalog helps locate parallels. These rules do not yet justify assigning ingredients to recipes.

[Catalog](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/378/catalog.tsv) · [Set comparison](https://github.com/Valery35/voynich-structure-research/blob/main/results/265-283/280-tests.tsv) · [Stages 430–432](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/422-432)

<a id="result-5"></a>

### A.5. Numbers and qualities in comparison with Avicenna

Book II of the *Canon of Medicine* provides known headings and degrees. Can word order alone reveal the structure of a working reference book?

After removing drug names from 789 nonempty entries, we found “Essence” in first position 594 times. “Nature” opened the second segment in 212 of 729 entries with further text, against a shuffled mean of 70.5. In all 298 entries where the two internal headings under study each occurred once, “Nature” preceded “Properties” or “Actions.”

Paragraph openings also stand out in the Voynich manuscript. But Hands 1, 2 and 3 have different leading prefixes on the second line, dsh-, ytc- and ych-. Physical lines can divide a topic anywhere. We cannot assign the meaning “Nature” to these three forms.

### Four qualities

We compared 121 manuscript passages with 88 formulas in Avicenna that explicitly state two degrees. We tried eight mappings of al/ar and ch/sh to heat, cold, dryness and moisture. Across 2,000 shuffles within hand and sheet groups, the fit was unexceptional (p = 0.936). On held-out sheets, loss rose from 1.132 to 1.237 bits per example. A lower value would have indicated improvement.

### Why four similar forms do not establish a table

Hand 2 uses yshedy, dshedy and dchedy on f75r. The missing ychedy appears in Hand 3 on f106r. Completing the quartet requires pooling entries. We cannot infer that all four forms describe a single object.

From f77r.16 to f107v.35 the outer words change from chedy … shedy to shedy … chedy. Both centers read qokaiin. At f80r.29 the first order occurs with qokain. This is a counterexample to a simple rule tying the stroke count to outer word order.

[Comparison with Avicenna](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/421) · [Stages 427 and 429–431](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/422-432)

<a id="result-6"></a>

### A.6. What we can infer about scribal practice

**The previous choice helps estimate the next one.** To predict ey or edy, we first used the stem alone, then included the previous ending from the same family on the line. We excluded all sheets of the test hand from training.

| Training → test hand | Correct with stem only | With previous choice |
|---|---:|---:|
| 2 → 3, ZL | 1,478 of 2,734 | 1,608 |
| 2 → 3, IT | 1,624 of 3,017 | 1,680 |
| 3 → 2, ZL | 1,945 of 3,054 | 1,832 |
| 3 → 2, IT | 2,137 of 3,343 | 2,037 |

Probability estimates improved in both directions. At a 50% decision threshold, correct choices increased only from Hand 2 to Hand 3. Both scribal habit and repetition within an entry could explain the dependence.

### Can a check confirm a faulty table?

In a simulation based on Avicenna, three scribes received copies of a table. Both scenarios altered about a quarter of the signs. We measured how often the same erroneous scheme emerged in two parts of the sample.

| Source of variation | Same erroneous scheme in both samples |
|---|---|
| Independent slips | 5 of 5,000 trials (0.10%) |
| Persistent error within each copy | 1,653 of 5,000 trials (33.06%) |

A faulty instruction can produce a stable pattern. Independence depends on the origins of the exemplars. Two scribes could have worked from related copies. **The manuscript’s actual error rate is unknown.** The simulated 25% cannot be assigned to historical scribes.

Proposed grille openings failed to predict consistent positions on the reverse of a sheet. Some patterns also appeared in generated text carrying no message. The tests leave open whether the scribes used a common cipher.

[Copying simulation](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/275) · [Ending prediction](https://github.com/Valery35/voynich-structure-research/blob/main/experiments/review/memory.py) · [Generative models](https://github.com/Valery35/voynich-structure-research/blob/main/research/en/04-generation.md)

</details>

<details>
<summary>B. Earlier research, provenance and limitations</summary>

## Detailed checks and sources for stages 1–421

### Predictive results

**Signs and boundaries.** In the [unspaced test](01-prediction.md), two previous EVA characters predicted 49.4% of next characters in ZL. The marginal baseline reached 12.8%. Longer contexts reached 50.2% across 165,182 positions. Combining six EVA sequences into single units gave 45.3% on the changed alphabet. Transcription conventions contribute to predictability.

A bidirectional model recovered 25,864 of 29,166 boundaries and added 2,648 false positives. F1 was 0.897 versus 0.899 with fixed context. Predicting characters across Currier groups reduced accuracy [in both directions](02-variation.md). Conversely, spacing helped [restore masked signs](spacing.md). Within group B, ZL accuracy rose from 75.04% to 76.35% on the 40,228 positions with a match among 43,339 candidates.

**Scale of dependence.** [Line tests](third.md) found 40 ZL lines where over half the tokens contained `ee`, versus a shuffled mean of 18.4. IT gave 50 versus 20.9. Shuffling also breaks local repetitions. The [grille test](03-grilles.md) did not reliably transfer predicted windows to the reverse of a sheet. [Simulations](04-generation.md) reproduced some features without a message.

**The ey/edy choice, stage 346.** The baseline distinguishes the training hand’s ten most frequent stems and pools the rest. The second model also knows the previous ending of this family in the same continuous stretch of line. Training excludes every sheet represented in the target hand.

|Train → test|Reading|Positions|Stem alone|With previous choice|
|---|---|---:|---:|---:|
|2 → 3|ZL|2,734|1,478|1,608|
|2 → 3|IT|3,017|1,624|1,680|
|3 → 2|ZL|3,054|1,945|1,832|
|3 → 2|IT|3,343|2,137|2,037|

The final columns count correct answers. At a 0.5 threshold, accuracy improves in one direction only. Mean logarithmic loss improves in all four comparisons. [Data](../../experiments/review/manual.tsv) · [Recalculation](../../experiments/review/memory.py). Repeated phrases could produce this dependence. We cannot distinguish a scribe’s memory from document structure.

### Links between text and drawings

**Labels.** On f72r1.9 hand 4 wrote `otaiin otain` by a zodiac figure. Both transcriptions show the same ordered pair on f78v.31 and f86v5.3 in hand 2 and f106v.29 in hand 3. On f104r.45 IT gives this pair while ZL gives `otaiin otaiin`. We exclude that example.

[Matching sets of at least three forms](../../results/265-283/280-tests.tsv) across 58 label series and 652 paragraphs yielded ten cross-hand links versus a shuffled mean of 11.95. In 248 paragraphs of Quire 20 we found [no exact matches for 18 single-token vessel labels](../../results/265-283/282-vessels.tsv). These data do not establish intentional references.

**Paragraph openings.** All three openings beginning with `pcho` on [f112v](../../experiments/340/report.en.md) include a separate `olkeedy` on lines 15, 20 and 27. It is absent from f115v.18. Outside sheet T5 there were zero hits in 30 such openings in ZL and 34 in IT. We require an entire first token in lowercase EVA letters. Including three additional comma cases in ZL leaves the hit count unchanged.

**Label catalogue.** Of [30 selected forms](../../experiments/378/catalog.tsv), 28 occur in Quire 20. The pair `qokeol okol` on f96r.5 recurs on f100v.17, while `chol cholody` on f96r.6 recurs on f100r.26. On f104v.27 `sheol` occurs three times consecutively. These matches identify locations to compare. They do not identify a plant or product.

### What can be counted

Indices 1–4 stand for `an / ain / aiin / aiiin` in an order chosen by the investigators. The [locus table](../../experiments/review/loci.tsv) specifies the selection rule for each example.

- **Contiguous forms.** Both readings show `keey dain saiin` on f76r.12. On f80r.30, f82v.22 and f111v.39, `qokain` precedes `shedy` or `chedy`, then one or two tokens and `shey`. The middle varies among `okaiin`, `qolkshey qotal` and `lkeey`. A common referent remains unverified.
- **Filtering by ending.** Five lines by two hands contain all four combinations of `qokaiin/saiin` with `okaiin/otaiin` after removing other endings. On f105r.21 three tokens intervene between `saiin` and `okaiin`.
- **Replacing forms with indices.** On f106r.24–25 and 46–47 we obtain 3 3 3 2 2 2. After `qokaiin`, the order of `okain` and `qokain` reverses. Matching ending lengths do not establish equal doses or arithmetic operations.

### Simulating errors

[Study 275](../../results/265-283/275-simulation.tsv) used 5,000 simulations per scenario. With 25% independent slips, both splits correctly identified the original scheme in 95.24% of runs. With one fixed substitution out of four in each of three copies, 24.91% of symbols changed and success fell to 53.02%. These rates describe a model. Historical error rates remain unknown.

### Scope of external verification

Use a fixed commit and identify the transcription versions. The [protocol](../../experiments/review/README.md) distinguishes reconstruction from source files, checks on supplied tables and verification of selected passages. Reproducing selected examples does not measure the probability of discovering them in a manuscript-wide search. Prospective tests require advance specification of the sample, alternative model and success criterion.

## Results and limitations

The analysis uses two transcriptions of Beinecke MS 408. Agreement between IT and ZL helps identify stable readings. Both transcribe the same manuscript.

### Recurrent forms on f80r and f103v

| Hand | Line | Five opening tokens |
|---|---|---|
| 2 | f80r.45 | okain shedy **qokan** chedy **qotain** |
| 3 | f103v.25 | sain olkeeey **qokan** oteedy **qotain** |

Both lines contain the same third and fifth tokens. The intervening token differs. The comparison does not establish that the passages describe the same object.

**Retrospective test.** We masked the ending of the fifth token. We excluded both target lines, the test sheet and all entries by the target hand. Four examples following a qok stem support qotain for f103v. All four occur on M5, two in one line. For f80r the two remaining examples disagree. Requiring exact qokan leaves no comparisons.

**Test of the proposed meanings.** We compared 121 manuscript spans with 88 formulas containing two explicit grades in Book II of Avicenna’s Canon. We tested eight assignments of al/ar and ch/sh to four qualities. The best directional fit was common under shuffling within hand and sheet (2,000 permutations, p = 0.936). Adding the markers increased held-out prediction loss from 1.132 to 1.237 bits per span. Neither highlighted frame contains al/ar. The comparison does not identify a sign for cold or dryness.

[Study 421, methods and tables](../../experiments/421/README.md) · [Interactive comparison](https://astra-voynich.burblingblock8.chatgpt.site/421.html) · [Archived software v1.0.6](https://doi.org/10.5281/zenodo.25338999)

## ASTRA 376–378 · One plant, two readings

[DOI 10.5281/zenodo.25322921](https://doi.org/10.5281/zenodo.25322921)

Two pairs on f96r recur on opposite sides of f100. On f104v, three consecutive sheol precede a line ending in cheody. Compare IT and ZL and inspect 30 labels. After separating f58, 28 forms reach Quire 20. The plant species, numerical scale and meanings remain open.

[Interactive edition](https://astra-voynich.burblingblock8.chatgpt.site/378.html) · [Atlas / Атлас](https://astra-voynich.burblingblock8.chatgpt.site/378.html#atlas) · [T1–T6](https://astra-voynich.burblingblock8.chatgpt.site/378.html#q) · [Study and data](../../experiments/378/article.en.md)

## General hypothesis

We test the hypothesis that several scribes produced an illustrated reference work or teaching manual using a shared notation that may have lost distinctions in the source material.

In our reconstruction, a compiler reduced structured material to a system of notation. The subject matter may have included medicine, pharmacology, astronomy and natural history. Scribes divided the work and resolved ambiguities as they arose. Flaws in a shared table, discrepancies between copies of the instructions, differences in training and incomplete checks could have erased distinctions in the source. Even a perfectly copied entry could then admit more than one reading.

### Who was learning from the book?

- **The reader.** The book could have served as a manual for aspiring physicians or apothecaries. A student might compare the properties of several preparations made from the same plant by studying a series of entries.
- **The scribe.** Apprentices could have learnt the notation through repeated practical exercises while making the book. Even a reference work intended for an experienced physician could then bear traces of training.

Both could be true. They call for separate tests. For the first, we looked for recurring [problem-and-solution patterns](../archive/S257.txt) and [numerical regularities](../archive/S256.txt). For the second, we asked whether [one of the five hands stood out as an instructor’s](../archive/S254.txt). Our strict problem template matched no more often than expected when shuffling words within paragraphs. We found neither a stable arithmetic key nor a hand we could confidently assign to an instructor. Both educational hypotheses remain open.

The identity of a possible patron and the existence of shared working tables remain unknown.

<a id="principle"></a>

## The ASTRA principle and human factors

**How we use Hanlon’s razor.** Hanlon’s razor cautions against assuming malice. Before concluding that a scribe deliberately complicated a spelling, we check whether the scribe could have copied an error from an exemplar.

**For equal predictive accuracy, we prefer the explanation requiring fewer assumptions.** Before adding an encoding rule, we test whether an ambiguous exemplar, differences in training or a copying error could produce the same effect.

This is our application of [Ockham’s principle of parsimony](https://plato.stanford.edu/entries/simplicity/). In simulation 275, a single incorrectly copied table entry altered a whole series of records. A systematic deviation is compatible with a single error in an exemplar. The simulation cannot establish the skills of the scribes of MS 408.

We compare explanations against cases that could contradict them. For example, f115v.18 refutes the universal claim that every paragraph opening beginning with pcho contains olkeedy on that line. The local observation on f112v stands.

An independent, reproducible reading of new folios that precisely described a later technology would challenge the proposed historical limits. That would require checking the date of the writing, possible additions and ambiguities in the reading.

Start at the scribe’s desk. What can he see as he writes the next sign? Where does he keep an intermediate result? How does he find his place in the exemplar after a line break? [The single-pass experiment](../archive/S145.txt) shows how to turn such questions into constraints on a model.

**Which observation calls for a more complex model?** If a simple rule reproduces a pattern, that pattern alone cannot justify an elaborate cipher. The same test applies to our own hypothesis. Inventing a fresh scribal error for every exception adds complexity too.

Before testing, specify the rules, a measurable prediction and a criterion for success. For example, predict the number of `i` signs in an ending from the part of the line already written. Test both models on the same fresh bifolios, keeping each entire sheet out of rule selection. An extra rule should consistently improve predictions. The workshop serves as a baseline for comparison. Even a successful prediction cannot by itself establish how the manuscript was made.

## What we recovered

In the [stage 264 model](../archive/S264.txt), transcription, page and paragraph onset identify a record. Each record contains ordered elements. For X + a + a run of i + n we keep the stem X, the number of i signs, neighbors and location. Zero means an is visible. Missing or unreadable data remain unknown. A candidate field can recur.

Both readings give the following sequence on f76r, lines 51–56.

| Line | EVA | Stem | Count of i |
|---|---|---|---:|
| 51 | raiin | r | 2 |
| 52 | otain | ot | 1 |
| 53 | saiin | s | 2 |
| 54 | qolaiin | qol | 2 |
| 55 | sain | s | 1 |
| 55 | ldaiin | ld | 2 |
| 56 | qokaiin | qok | 2 |

The stem s occurs twice, first with two i signs and then with one. This can be checked without assigning s a meaning. Grades and quantities are conjectural. Paragraphs provide convenient observation boundaries. Matching line distances removed the excess of repeated stems with different values in the test split. Matching labels to entries by shared words also failed validation.

## Tests that shaped the conclusion

- **Shared form.** We obtained 721 records in ZL and 752 in IT, two readings of one manuscript. On 24 test bifolios, excluding the target hand from training, 83.4% and 83.9% of candidates had a previously seen combination of stem and position. Predicting the exact count of i was less accurate than using position alone. Scribal variation supplied no general key. [Results by hand](../../results/v1/validation.tsv)
- **Human factors.** In the [workshop comparison](../../results/v1/workshop.tsv), adding a hand-specific adjustment reduced accuracy from 69.7% to 67.2% in ZL and from 69.3% to 66.2% in IT. Hands 4 and 5 each had only one test bifolio. These figures cannot establish scribal competence.
- **Irreversibility.** Of [184 formulas from Avicenna](../archive/S262.txt), 69 specified two separate grades. They differed in 67 cases. Merging I and II left 25 distinguishable pairs out of 69 (36.2%). Analogous manuscript windows gave 35.3% and 37.6%. The merger was selected after a search. [Class frequencies](../../results/v1/direction.tsv) diverged. A [generator forbidding repetitions](../../results/v1/models.tsv) reproduced one feature of meaningful input.
- **Attempted reading.** Searching 1,048,320 keys per transcription produced 3 matches in 972 test windows in ZL and 3 in 1,346 in IT. None had separate grades. The [trial key](../archive/S263.txt) produced no validated translation.
- **Correcting our own error.** All 82 ZL pairs on f17v agreed because requiring a left neighbor excluded both counterexamples at line starts. Controlling for position removed the excess. [Stage 261 review](../archive/S261.txt)

Some patterns persisted after information was lost. A generator produced similar patterns without an underlying message. These features alone cannot identify the original language, the meanings of the signs or the method of writing. We tested several hypotheses on the same leaves, so those results are interdependent.

## Provenance and limits of attribution

### Two sums and a small barrel

In [a letter to Athanasius Kircher](https://www.voynich.nu/letters.html#mm65), Jan Marek Marci recounted what Raphael Mnishovsky had told him. Emperor Rudolf II had owned the manuscript and given **600 ducats** to the person who brought it to him. Marci did not name the bearer. He also mentioned an attribution to Roger Bacon, on which he reserved judgment.

[Stefan Guzy](https://ceur-ws.org/Vol-3313/paper16.pdf) followed a second trail through financial records. In 1599 Karl Widemann, a physician in Augsburg, sold Rudolf II a collection of books for **600 Rhenish gulden**. Zacharias Geizkofler helped arrange the transaction. An [entry dated 25 February 1600](https://www.voynich.nu/sources.html#wide) concerning shipping expenses mentions “a small barrel of all manner of curious books.”

The number 600 matches. The currencies differ, as do the objects of the two accounts. The price of a collection tells us little about the price of any individual volume. Until someone identifies MS 408 among those books, Widemann remains a candidate for the sale of the manuscript. Whether Bacon’s name ever came up in the negotiations is unknown.

### From the first leaf to Yale

- **Prague, 1608–1622.** The name of court apothecary Jakub Horčický of Tepenec survives at the foot of the first leaf. His noble title helps date the inscription. We can compare it with [marks in other books from his library](https://www.voynich.nu/extra/sinapius_books.html).
- **Prague, 1637–1639.** Georg Baresch sought Kircher’s help. In [a letter dated 21 April 1639](https://www.voynich.nu/letters.html#gb39) he suggested a medical subject on the evidence of plants, stars and what he took to be chemical symbols. We see the same illustrations. The agreement shows how far back this interpretation goes, but offers no independent test of our hypothesis.
- **Prague to Rome, mid-1660s.** The volume passed from Baresch to Marci, who sent it to Kircher with the letter that preserved the story of the price.
- **Italy to New York to New Haven, 1912–1969.** Wilfrid Voynich bought the manuscript from the Jesuits. After his death it passed to Ethel Lilian Voynich and then to Anne Nill. In 1961 [Hans Kraus bought it for $24,500](https://www.voynich.nu/history.html#kraus). He found no buyer at $160,000 and [gave it to Yale University](https://beinecke.library.yale.edu/collections/highlights/voynich-manuscript) in 1969.

### How to test the Augsburg lead

[Widemann’s house once belonged to the physician and botanist Leonhard Rauwolf](https://www.voynich.nu/history.html#widemann). Whether the library went with the house is an open question. The place to start is with the other books in the shipment. Independently identifying even one volume would give us old shelfmarks, numbering or ownership inscriptions to compare with MS 408. Even a confirmed sale in 1599 would leave open where the book was made in the fifteenth century and for whom.

## Selection bias and reproducibility

The original comparison on f17v excluded two tokens by construction. The revised analysis reports the selection criterion and its effect on the result.

**ASTRA aims to reconstruct the document’s information structure and production process within the limits of the surviving evidence.** The next test is to predict in advance where a field appears in new material, what values it permits and when the model will fail.

</details>

<a id="sources"></a>

## Sources and supporting tests

### Manuscript and historical documents

- [Beinecke MS 408, Yale University](https://collections.library.yale.edu/catalog/2002046). Compare the lines on [f80r](https://collections.library.yale.edu/iiif/2/1006218/full/full/0/default.jpg) and [f103v](https://collections.library.yale.edu/iiif/2/1006255/full/full/0/default.jpg).
- [Marci’s letter to Kircher](https://www.voynich.nu/letters.html#mm65) reports a purchase. The [shipping record](https://www.voynich.nu/sources.html#wide) concerns a consignment of books. These documents do not establish that it included MS 408.
- [Avicenna, Canon of Medicine, OpenITI](https://github.com/OpenITI/0450AH/tree/master/data/0428IbnSina/0428IbnSina.QanunFiTibb). Stage 421 used lines 9048–19629 of the [digital text](https://github.com/OpenITI/0450AH/blob/master/data/0428IbnSina/0428IbnSina.QanunFiTibb/0428IbnSina.QanunFiTibb.Shamela0010706-ara1.completed).

### Transcriptions and scholarship

- [IT 2a and ZL 3b](https://www.voynich.nu/transcr.html), [Lisa Fagin Davis’s attribution of hands](https://www.voynich.nu/writing.html#davis) and [folio f17v](https://www.voynich.nu/q03/index.html#f17v). The [ASTRA data register](../../data/README.md) lists versions and credits.
- [The Getty Museum](https://www.getty.edu/art/exhibitions/making/) describes manuscript production. [Stefan Guzy](https://ceur-ws.org/Vol-3313/paper16.pdf) examines records of the 1599 transaction.
- [Montemurro and Zanette](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0066344) study word distribution, [Sterneck, Polish and Bowern](https://arxiv.org/abs/2107.02858) compare page clusters and [Timm](https://arxiv.org/abs/1407.6639) examines copying of similar forms.

### ASTRA tests

[Single-pass writing](../archive/S145.txt) and [variation in a single pass](../archive/S147.txt) concern models of text production. See the [methods](production.md), [model comparisons](../../results/v1/models.tsv) and [scribal results](../../results/v1/workshop.tsv). The stage notes are in Russian.

<a id="canon"></a>

**Sampling Avicenna.** [Stage 262](../archive/S262.txt) selected opening formulas in the الطبع section. Of 184 matches, 69 gave two grades. [Stage 421](../../experiments/421/prepare.py) searched across Book II without requiring a section opening but restricted the preposition. Of 222 matches, 88 gave two grades. The proportions are not directly comparable.

<a id="fields"></a>

[246. Record structure](../archive/S246.txt). We found order within paragraphs. A common set of required and optional fields remains unconfirmed.

<a id="hands"></a>

[254. Finding the master](../archive/S254.txt). When we transferred rules among five scribal hands, no hand consistently stood out as the teacher.

<a id="copies"></a>

[242. A family tree of versions](../archive/S242.txt) and [255. Related tables](../archive/S255.txt). Some features grouped together repeatedly. We could establish neither the number of copies nor who copied whom.

<a id="task"></a>

[257. Problem and answer](../archive/S257.txt). We tested the pattern on a modern arithmetic exercise. In the ZL manuscript test split it matched three times against 5.09 expected. See also [stage 256](../archive/S256.txt).

<a id="images"></a>

[249. Counting figures](../archive/S249.txt). A table fitted to figure counts did not transfer reliably to another section.

<a id="errors"></a>

[149. A faulty table and a slip of the pen](../archive/S149.txt) and [262. Merging grades](../archive/S262.txt). In a simulation, a single systematic substitution changed the statistics of an entire set of medicinal formulas.

<a id="limits"></a>

[137. Boundaries and meanings](../archive/S137.txt). We recovered most boundaries in a synthetic cipher. Neighboring signs did not yield a reliable table of meanings.

<a id="common"></a>

[240. A common exemplar](../archive/S240.txt). The study identified 24 candidate shared spelling preferences.

<a id="trial"></a>

[263. A trial key](../archive/S263.txt). After searching 1,048,320 keys per transcription, we found three matches in each test split. No reading was verified.

<a id="selection"></a>

[261. Pair selection on f17v](../../experiments/261/README.md). In ZL the selection rule excluded `qoain` and `dain` at the start of lines 17 and 19. Including the line boundary changed the match rate from 82/82 to 82/107.

---

**Literary parallel.** In [“On version control”](../../stories/startup.md#ch3), the scribes receive a correction and try to establish which of three copies counts as the original. The scene illustrates a question left open by [study 255](../archive/S255.txt). Can shared variants tell us who copied from whom?
