# ASTRA 1.0 · Reverse engineering a fifteenth-century information system

[Русский](../ru/astra-1.md) · [Results of all 264 stages](stages.md) · [Reproduction](../../experiments/264/README.md) · [Authorship](../../AUTHORS.md)

> The patron wanted the book finished by Easter. Nobody mentioned that someone would have to read it.

## General hypothesis

**The Voynich manuscript was a collective effort to produce a specialist reference book. Its compiler reduced meaningful source material to a system of notation. Some distinctions between source values disappeared in the process. By the time the book was finished, the transformation had no unique inverse.**

In this reconstruction the book served a practical purpose. The compiler knew the subject. Scribes shared instructions, divided the work and resolved ambiguities as they arose. An error in the original table recurred across hands. A faulty copy of the instructions affected part of the production. An omitted or extra stroke could remain local. Checking the finished book required someone who could compare it with the source.

A medical handbook illustrates this kind of project. One item can have several properties, two properties can share one grade and a mixture can take several entries to describe. The patron’s profession, the deadline and the number of copies of the instructions are unknown. The epigraph is a joke.

**ASTRA’s principle.** Additional cipher complexity earns its place if it predicts unseen bifolios better than a simple workshop model. An explanation based on errors also needs testing. It loses force if every exception requires a new story.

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

## Who checks the whole book?

In our reconstruction everyone could have completed their own assignment competently. Who checked whether another person could read the book? We found a modern counterpart in our own work. An AI assistant can build a table, calculate a result and write a coherent account of it. All three steps can preserve the same selection error. That happened with the 82 pairs on f17v. We publish both the effect and the reason for revising it.

**ASTRA aims to reconstruct the document’s information structure and production process within the limits of the surviving evidence.** The next test is to predict in advance where a field appears in new material, what values it permits and when the model will fail.
