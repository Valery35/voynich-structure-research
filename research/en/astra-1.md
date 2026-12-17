# ASTRA · Structural analysis of the Voynich manuscript

[Русский](../ru/astra-1.md) · [Search stages 1–421](https://astra-voynich.burblingblock8.chatgpt.site/archive.html) · [Verification](../../experiments/review/README.md) · [Authorship](../../AUTHORS.md) · [The Logic of the Manuscript](logic.md)

<a id="findings"></a>

## Findings through stage 421

**The ASTRA hypothesis.** The Voynich manuscript is a fifteenth-century working book. Several scribes compiled material from different sources using shared conventions. In our reconstruction, a drawing helps locate an object, a label identifies it and recurring parts of an entry reserve space for its attributes. Such a reference book could also have served to train its users.

**What we recovered.** After spaces were removed, a model located 25,864 of 29,166 transcription boundaries on held-out bifolios. For `ey` versus `edy`, knowing the preceding ending in the line improved probability estimates in all four tests between hands 2 and 3. Yet a rule that worked three times on f112v failed every time outside its bifolio.

**An error can survive validation.** In a simulation using Avicenna, we altered about a quarter of the signs in two ways. With independent slips, both samples yielded the same wrong pairing in 5 of 5,000 trials. With a fixed error in each copy of the table, that happened in 1,653 of 5,000 trials. [Code and data](../../experiments/275/README.md). The manuscript’s historical error rate is unknown.

[Yale Library](https://beinecke.library.yale.edu/beinecke/collections/beinecke-cipher-voynich-manuscript) reports that the materials of MS 408 are consistent with those of fifteenth-century manuscripts. Fifteenth- and sixteenth-century sources provide historical comparisons. Resemblance to a later source does not date an entry. Dating the materials cannot establish what the text says.

**Local patterns recur in transcriptions of MS 408.** They help predict some signs and boundaries, locate similar passages on different folios and identify conditions under which similarities disappear. No reading of numbers, plant properties or recipes has been established.

[Reproduce the analysis](https://github.com/Valery35/voynich-structure-research/tree/main/experiments/review) · [Check the loci](../../experiments/review/loci.tsv) · [Stages 1–264](stages.md) · [Stages 265–283](265-283.md) · [Index 284–421](../../experiments/review/stages.tsv)

Stage numbers record the course of the project. We repeatedly selected and revised rules on the same material. These studies do not constitute independent confirmations. The index marks excerpts from working notes without published calculations.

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

**Working heuristic.** ASTRA adapts Hanlon’s razor to manuscript analysis. The familiar formulation concerns the attribution of malice. Our version addresses the risk of interpreting a persistent error as a deliberate complication of the notation.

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

These experiments show how structure can survive loss and how a generator can produce similar patterns. Whether the manuscript had recoverable source text remains open. Its language, sign meanings and historical production method remain unidentified. The stages are related and test leaves were reused.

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
