# ASTRA · Reconstructing how the manuscript was made

[Русский](../ru/production.md) · [Project home](../../README.md) · [Fifth report](memory.md) · [Sources and data](../../data/README.md)

**A principle for reconstructing production.** Before attributing a pattern to deliberate design, test whether it could arise when people produce, copy, preserve or transcribe a manuscript. A feature can recur reliably without anyone having intended it.

This is a research plan. ASTRA’s published results leave open whether there was a cipher, a source text or a set of working tables.

## One error, many repetitions

Imagine two signs joined by a fine stroke in an exemplar. One copyist takes the stroke to be part of a sign. Another thinks the pen merely trailed across the page. If two scribes consult the first copy, they may share a distinctive habit. A single decision could account for a hundred occurrences. Those occurrences would hardly constitute a hundred independent pieces of evidence about the origin of the variant.

The number of exemplars, if any, remains unknown.

## From observation to explanation

| What ASTRA found | What remains to be tested |
|---|---|
| [The position of a space](spacing.md) helps recover a missing sign. The physical width of the gap adds little consistent information. | Did the boundary arise during encoding, writing or transcription? Start by matching the same locations in ZL, IT and the image. |
| [Within a line](memory.md), the last sign helps predict the start of the next token. The association is weak across line breaks. | Can familiar combinations at token boundaries account for the effect? Compare the text with a generator that can consult only the last sign. |
| [Similarity between neighbouring lines](memory.md) depends on the range over which lines are shuffled. | If a scribe copies by analogy, proximity to a particular model should help beyond the similarity of the passage as a whole. |

Agreement between two transcriptions of one manuscript shows robustness to the choice of reading. Independent confirmation requires other data or tests set aside in advance.

## Six working models

Several may contribute to a single feature. The last column describes what would weaken each explanation.

| Model | How the feature arises | Test and reason to reconsider |
|---|---|---|
| **Common exemplar** | Several scribes inherit the same rules. | Infer a rule without one hand and predict its variants. A common exemplar has less support if it adds no predictive value after accounting for section and position. |
| **Loss of distinctions during encoding** | Two distinct passages yield the same written form. | Demonstrate two readings of a single encoded passage from a known text. If admissible boundaries and context always resolve the collision, this example of information loss falls away. |
| **Working copy** | Several users of one table reproduce a single copying error. | Use one set of variants to predict which hands share another rare feature. If the grouping changes with section or transcription, the case for a shared copy weakens. |
| **Writing by analogy** | A scribe consults an earlier passage. | Compare similar forms above and below the target at equal distances, controlling for line composition. Equal predictive value in both directions leaves the direction of copying unresolved. |
| **Interpreting instructions** | A scribe consistently resolves an ambiguity in a particular way. | Test the same hand in another section. A choice that follows the subject and fails to travel with the hand weakens the case for an individual rule. |
| **Workshop practice** | Limited space or a late amendment changes the way a scribe writes. | Check shortening against available space on the scan. For an amendment, look for several rules changing together in an independently established production sequence. Without that chronology, we cannot tell which version came first. |

## A first experiment with working copies

1. **Separate observations from assumptions.** Record the variant, location, hand, section, bifolium, position and confidence in the reading. Treat forms such as `ain / aiin` and `ey / edy` as candidates for comparison. They may have different meanings.
2. **Specify competing explanations.** Compare a single exemplar, several copies and individual rules. Include a control in which section, line position and sign frequencies account for all variation. Leave the number of copies open.
3. **Test the method on a known history.** Give the models the same text and table. In one trial change a single cell when copying the table. In another introduce the same number of discrepancies independently while writing. Include generation without a source message. Withhold the ancestry of the copies and test whether the analysis can recover it.
4. **Separate training and evaluation.** Hold out entire bifolios. Infer groups of hands from one set of sign families and test predictions on others. Tune parameters only on training data. Flag cases where hand and subject cannot be separated.
5. **Compare outcomes.** Report gains in bits per choice, variation across bifolios and the number of additional rules. Prefer the simpler model when predictions are comparable. If the method finds shared ancestry where no copies existed, revise the method first.

Even a stable grouping of variants cannot by itself identify the ancestral form. Shared scribal training could produce a similar pattern. An error confined to a lost decoding table might leave no trace on the parchment at all.

## Related work

[Torsten Timm](https://arxiv.org/abs/1407.6639) examines similar spellings and copying with modification. [Sterneck, Polish and Bowern](https://arxiv.org/abs/2107.02858) relate page clusters to scribal hands and subject matter. [Michael Greshko’s Naibbe](https://doi.org/10.1080/01611194.2025.2566408) provides an example of enciphering known text. Each suggests a different control for ASTRA. The [comparison of external hypotheses](../../memory/external.md) in Russian outlines questions that can be tested separately.

---

**Literary illustration.** In [“On the Division of Labour”](https://astra-voynich.burblingblock8.chatgpt.site/matteo.html#on-the-division-of-labour), two scribes compare their copies of a table. A fine stroke joins two signs in one copy. A whole series of later entries depends on whether they treat it as part of the sign or a trace of pen movement.
