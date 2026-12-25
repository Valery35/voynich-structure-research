# Do figures beside oky reach farther?

**No consistent advantage.** In Sagittarius both neighbours reach farther. Scorpio changes order when we inspect the original. In Leo the choice of figure matters. None of the three inner rings yields a securely measurable, separate hand-to-star thread at the proposed labels.

Following [BTTP1605’s proposal](https://github.com/alxbouchard/voynich-research/issues/66#issuecomment-8062185014), we measured the drawings independently of Alex Bouchard’s visual assessment. We knew his conclusion and the approximate Pisces location. The [four label addresses](https://github.com/Valery35/voynich-structure-research/blob/main/collaboration/oky/hits.tsv) agree in ZL and IT. The clock positions refer to text. Assigning a nearby person requires a separate judgement.

## First pass · partially masked

One AI assessor marked shuffled, rotated crops before matching them to labels. Parts of the lettering remained visible during layout and at some edges. Of 51 windows, 45 received provisional points. Windows can overlap and need not represent distinct people. Ranks run from longest shoulder–hand distance down, within each set of scored windows.

|Label|Window|Rank|Sensitivity|
|---|---|---|---|
|f73v.25|21|8 / 9|4–8|
|f73r.26|25|6 / 10|4–9|
|f72v3.22 ?|28|7 / 7|5–7|
|f70v2.6 · oky.ody|38|13 / 19|10–16|
|f72v3.22 ?|39|1 / 7|1–3|

Sensitivity shows the middle 90% of ranks from 1,000 independent uniform coordinate perturbations of ±5 crop pixels. This cannot detect a mistaken elbow or a wrong figure. In Leo, window 39 mixes landmarks and window 28 covers the standing figure. The two extreme ranks cannot be assigned to the two people flanking the label.

## Open review · 13 figures

Each pair gives **shoulder to hand / hand to star centre** in original image pixels, rounded estimates. Compare within a row only. The second number includes the star radius. The values measure pose and proximity. Neither measures a drawn thread. Select a folio for an overlay. Red marks the shoulder, blue the hand, orange the star and teal a possible stroke.

|Folio|Previous|Candidate|Next|
|---|---|---|---|
|[f73v](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/audit-D.jpg)|51 · 106.1 / 43.1|21 · 93.0 / 78.6|7 · 113.0 / 61.5|
|[f73r](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/audit-A.jpg)|49 · 77.5 / 52.0|25 · 86.0 / 45.7|31 · 49.7 / 100.1|
|[f72v3 A](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/audit-B.jpg)|39 · 126.2 / 141.8|28 · 110.9 / 75.1|43 · 102.4 / 48.3|
|[f72v3 B](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/audit-B.jpg)|28 · 110.9 / 75.1|43 · 102.4 / 48.3|6 · 84.2 / 58.0|
|[f70v2](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/audit-C.jpg)|33 · 65.4 / 51.2|38 · 55.8 / 39.1|18 · 66.2 / 51.0|

**Sagittarius.** The hand points nearly straight towards the star but stops farther from its centre than either neighbour. A gap precedes a possible ray. Direction and reach give different answers.

**Scorpio.** Window 25 was shorter than both neighbours in the first pass. It becomes longer in the open review. Its 8.5 px lead over 49 is smaller than the coordinate shifts tested in this review (±10 px per axis). The hand and rays are hard to separate.

**Leo.** We reassigned the four figures in order. The faint label falls between standing 28 and leaning 43. The latter is closer to its star, yet its shoulder–hand distance is shorter. Neither exceeds both immediate neighbours. The fold limits comparisons farther around the ring.

**Pisces, outer ring.** The possible descending stroke beside figure 38 measures about 25 px along the trace and 25 px straight across. Neighbours 33 and 18 give 35/35 and 35/34 px. All three have the motif. The boundary between ray, stem and hand is uncertain.

## What remains unresolved

We could not establish endpoints for independent threads or reliably count their crossings and breaks. The tentative segments include possible rays and contours. Ranking them as threads would give misleading precision. The geometry supplies no consistent support for reading oky as “extend”. This does not decide the meaning or test “wrap”.

## Replication

Give a new assessor only the [masked kit](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/blind-kit.zip) before opening the [data and scripts](https://github.com/Valery35/voynich-structure-research/tree/main/collaboration/rings). [CSV 1](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/points.csv) · [CSV 2](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/rings/audit.csv)

Beinecke MS 408 · Yale University Library · [f70v2](https://collections.library.yale.edu/catalog/2002046?child_oid=1006200) · [f72v3](https://collections.library.yale.edu/catalog/2002046?child_oid=1006204) · [f73r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006206) · [f73v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006207)

[ASTRA](https://astra-voynich.burblingblock8.chatgpt.site/rings.html) · [Русский](README.ru.md) · [Methods](METHODS.md)

## Compare three annotations

The comparison script measures how far apart the hand positions and stroke endpoints fall on each card. The three-way results are pending. Save your scores before opening the bundle, which includes ASTRA’s marks.

[Python](compare.py) · [Compare three annotations](COMPARISON.en.md) · [ZIP](ASTRA-rings-compare.zip)
