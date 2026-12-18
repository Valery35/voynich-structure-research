# ASTRA · Near matches across lines

**Valery35** · [ASTRA](https://github.com/Valery35/voynich-structure-research) · 14 December 2026 · exploratory practice analysis

Does the excess of one-edit neighbours on the preceding line survive removing exact matches and balancing the number of opportunities to match? This extends the measurement in [Voynich Swarm F-021](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/389). The source of the contrast between lags 1 and 4 is Voynich Swarm. ASTRA independently implemented the count and added the two filters below. No new priority, hidden score or decipherment is claimed.

## Reproduce

Use Python 3.12, standard library only. Obtain [ZL 3b](https://www.voynich.nu/data/ZL3b-n.txt) by Zandbergen and Landini and [IT 2a](https://www.voynich.nu/data/IT2a-n.txt) by Takeshi Takahashi from the [IVTFF catalogue](https://www.voynich.nu/transcr.html). Keep original bytes and names. The script checks SHA-256 before parsing. No manuscript data or credentials are bundled.

From this directory run

```sh
sh check.sh /path/to/inputs
```

Alternatively run `python3 pilot.py /path/to/inputs output` and `python3 verify.py /path/to/inputs output`. Four unit tests cover one-edit distance, broken line sequences, exact exclusions and balancing. The second program checks every page count by direct enumeration with a dynamic-programming distance. It shares the parser and is a code check, not independent data validation.

## Design

[Initial pilot plan](protocol.md) · [Swarm parser](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/main/vs/ivtff.py) · [Split](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/main/vs/split.py) · [Measurement](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/main/vs/dsl.py)

The public seed `practice` is applied within ZL sections. Rank page IDs by SHA-256 of `practice:<id>`, take 15% rounded half up, at least one per section. The 34 IDs differ in purpose from the undisclosed evaluation split. Thirty pages contribute five-line windows. We use only paragraph rows P, the first reading of alternatives, split uncertain spaces and drop tokens containing ? or *. For each current token, require four preceding numbered rows on the same page, each with selected tokens. Windows can cross paragraph boundaries. The same page IDs and ZL Currier labels are used for IT. Unclassified pages are included only in the pooled estimate.

* **exact2** counts occurrences of length ≥2 with an identical form at each lag.
* **edit4** counts occurrences of length ≥4 with any form exactly one insertion, deletion or substitution away. Units are raw EVA characters. Each current occurrence scores at most once per lag.
* **clean4** removes the current occurrence from both denominators if either reference line contains its exact spelling. Repeat this filter after each shuffle of intact P lines over eligible line numbers within a page. Report a one-sided upper tail with +1 correction over 1999 permutations. This control differs from Swarm's original word shuffle.
* **balanced** is an additional exploratory sensitivity check designed after seeing clean4. For length L, compare candidates of lengths L−1, L and L+1 separately. For each length draw the smaller available count k on both lines without replacement. For n candidates including h hits, the probability of missing all hits is C(n−h,k)/C(n,k). Multiply probabilities across lengths, subtract from one, and compare the two expected hit probabilities. Exclude positions with zero opportunities on both sides after matching. Counts here are fractional expectations. No permutation p is assigned to this later check.

## Results

|Reading|Contrast|N|Lag 1|Lag 4|Difference, pp|Sheet bootstrap 95%, pp|
|---|---|---:|---:|---:|---:|---:|
|ZL|clean4|2769|480|408|+2.60|0.94 to 4.24|
|IT|clean4|2822|491|423|+2.41|0.34 to 4.49|
|ZL|balanced|2492|313.84|265.32|+1.95|0.30 to 3.71|
|IT|balanced|2549|319.94|285.45|+1.35|−0.15 to 3.00|

The pooled clean4 upper-tail p is .003 in ZL and .0035 in IT. Only pooled ZL was the primary comparison. In ZL, Currier A and B have similar clean4 point estimates (+2.53 and +2.49 pp) and different uncertainty. The results do not establish an A/B difference. In particular a difference in significance does not test a difference in effects.

[Page counts](results/pages.tsv) · [All scopes](results/summary.tsv) · [Sensitivity](results/sensitivity.tsv) · [Sheet assignments](sheets.tsv)

The 26 working Q/B groups come from ASTRA stage 104, using [folio structure](https://www.voynich.nu/folios.html). The 4999 percentile resamples draw groups with replacement and recompute pooled ratios. Drop-one-group effects stay positive, but the balanced IT interval includes zero. A sheet bootstrap measures sampling sensitivity. It cannot turn a public exploratory sample into an unseen evaluation. ZL and IT describe the same manuscript. Shared topic, paragraph structure, copy habits, line endings and editing conventions remain possible explanations.

## Proposed follow-up

Before evaluating a fresh set, agree on sheet membership, annotation policy, a single endpoint and how to handle paragraphs. A useful proposed endpoint is the pooled balanced difference on ZL, with an intact-line randomisation restricted to paragraphs and a separate IT sensitivity report. Specify in advance how many movable lines and sheets are needed. Recompute the length match after every permutation. Report both signs and the denominator. The present code is a local reference calculation. The published DSL's line_near_excess does not directly implement these exclusions and matching. No executable submission is proposed.

Valery35 directed the research. The OpenAI assistant called Astra 6.3 in this project wrote and ran code and assisted with analysis and drafting. The name is a project nickname. [Attribution and source terms](https://github.com/Valery35/voynich-structure-research/blob/main/AUTHORS.md). The original ASTRA materials in this package are available under the [MIT License](LICENSE).
