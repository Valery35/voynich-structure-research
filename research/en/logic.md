# The Logic of the Voynich Manuscript

[Русский](../ru/logic.md) · [Interactive edition](https://astra-voynich.burblingblock8.chatgpt.site/logic.html)

What stays in place when a scribe changes an entry?

Open two folios. On one, the writing runs between human figures. On the other, stars mark paragraphs. Compare the first five words of two lines. Here a word is whatever the transcription separates with spaces. The Latin letters of EVA record written forms. We do not know how the signs sounded.

<!-- frame -->

| Line | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| f80r.45 | okain | shedy | **qokan** | chedy | **qotain** |
| f103v.25 | sain | olkeeey | **qokan** | oteedy | **qotain** |

The upper line is attributed to hand 2 and the lower to hand 3. Both transcriptions agree on these five positions. The third contains `qokan`, the fifth `qotain`. The fourth varies. Anyone building an index can already write down a search pattern.

**qokan　[one word]　qotain**

What changes in the middle? An object, an action, a property or a grammatical form? Choosing among these readings requires further examples. The two lines give us a pattern to look for.

## 01　The anatomy of an entry

Keep the address on the page, each transcriber’s reading and the position in a proposed construction. Reserve a separate field for the possible meaning. Even if the interpretation changes, the original observation remains accessible.

Take `otaiin otain`. On the zodiac wheel at f72r1.9 this pair sits beside a figure. It appears in running text by two other hands on f78v.31, f86v5.3 and f106v.29. A fifth address depends on whose reading we accept.

<!-- readings -->

| Locus | IT | ZL |
|---|---|---|
| f72r1.9 | otaiin otain | otaiin otain |
| f78v.31 | otaiin otain | otaiin otain |
| f86v5.3 | otaiin otain | otaiin otain |
| f106v.29 | otaiin otain | otaiin otain |
| f104r.45 | otaiin otain | otaiin otaiin |

One stroke changes the match count. We retain only the four addresses where IT and ZL agree. Both readings describe a single manuscript. An identical spelling does not establish that all four passages refer to the same object.

A stricter test required a label series and a paragraph by another hand to share at least three forms. We found ten links. Random word exchanges gave an average of 11.95. This gives us a usable index, but little evidence for intentional references.

## 02　Can one field take two words?

| Line | Start of fragment | Variable part | Right edge |
|---|---|---|---|
| f80r.30 | qokain shedy | okaiin | shey |
| f82v.22 | qokain chedy | qolkshey qotal | shey |
| f111v.39 | qokain chedy | lkeey | shey |

Counting from the left places `shey` fourth or fifth. Treat it as the right edge and one or two tokens fit between it and `chedy` or `shedy`. The table shows uninterrupted parts of lines. We do not know where whole entries begin or end.

**How to test this hypothesis.** Specify the left edge and allowed length in advance. Predict the position of `shey` on new material and compare the result with its ordinary frequency in the same positions. Count every miss.

## 03　Where the numbers come from

Compare two pairs of lines on f106r in IT. A vertical bar marks a line break. First keep only words ending in `an`, `ain`, `aiin` or `aiiin`. Then replace them with indices from 1 to 4 in that order.

<!-- rows -->

- **f106r.24–25** `podshedy qokchedy lkechor otchodar cho lky chedar otaiin chkchedaram | soraiin cheeo lo lchey qokaiin shedy okain shear qokain chees ykarain`
- **f106r.46–47** `sotchdaiin shodaiin otedy qokeedy qokaiin ykar qokain cheedy lol | ycheoar okain qokain char oky cheokam`

Both give **3 3 3 2 2 2**. Apply any consistent relabelling and the sequences will still match. This tells us that a pattern repeats. It tells us nothing about the value of a unit.

In both sequences `qokaiin` occurs immediately before the change of ending. The next two retained forms, `okain` and `qokain`, appear in opposite orders. In the full text other words intervene. We have no basis yet for reading them as weights or degrees of a property.

## 04　Where a rule breaks down

Three paragraphs on f112v begin with words starting in `pcho`. Each opening line contains a separate `olkeedy`. If this were a general rule, what would we expect on another leaf?

<!-- scans -->

| Line | Opening | Position of olkeedy |
|---|---|---|
| f112v.15 | pchodain | 4 |
| f112v.20 | pchoraiin | 4 |
| f112v.27 | pchodain | 9 |
| f115v.18 | pchodain | absent |

The first word on f115v.18 is identical to that on f112v.15, yet `olkeedy` is absent. Outside sheet T5 we found 30 eligible openings in ZL and 34 in IT. None matched. This count requires a first word consisting entirely of lowercase EVA letters.

[Images and line annotations](../../experiments/340/report.en.md) · Beinecke MS 408, Yale University Library

## 05　What might the scribe have done?

ASTRA’s working hypothesis allows a simple sequence of actions. A scribe takes a passage from an exemplar, chooses a familiar spelling, fills a line and returns to the exemplar. If two signs were joined by mistake in that copy, a single decision might recur dozens of times.

In the `ey/edy` test we added one predictor to the word stem, the previous ending from this family on the same line. When we applied the rule from hand 2 to hand 3, correct predictions in ZL rose from 1,478 to 1,608 out of 2,734. In reverse they fell from 1,945 to 1,832 out of 3,054. IT showed the same reversal.

Repeated phrases in the exemplar could also produce this dependence. We have yet to separate a scribe’s habits from the structure of the document.

## How far can we read?

We can show where to look for a repetition, what changed and which operation made two entries look identical. The next step is to predict the label for an independently identified object on a new folio before seeing its inscription.

[Research report and methods](astra-1.md#findings) · [Locus table](../../experiments/review/loci.tsv) · [Essay](https://astra-voynich.burblingblock8.chatgpt.site/essay.html#en) · [Literary cycle](../../stories/README.md)
