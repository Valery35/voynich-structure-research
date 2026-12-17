# ASTRA · Structural analysis of the Voynich manuscript

[Русский](../ru/astra-1.md) · [Results of all 264 stages](stages.md) · [Reproduction](../../experiments/264/README.md) · [Authorship](../../AUTHORS.md)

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

## The ASTRA principle

**Before attributing extraordinary intellectual powers to the makers of the manuscript, we should first explore how far ordinary fifteenth-century working practices can account for what we see.**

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

## Who sold the manuscript to whom?

*An imaginary scene at the court of Rudolf II*

“Sir, this book is impossible to read!”<br>
“Precisely why, Your Imperial Majesty, it costs six hundred ducats.”

On stage, all it takes to identify the book is a pointing finger. In the archives we are still looking for the equivalent of that gesture.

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
