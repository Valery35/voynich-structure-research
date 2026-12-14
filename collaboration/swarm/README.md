# Collaboration with Voynich Swarm · proposal

[Русский](README.ru.md) · [ASTRA](../../README.md) · [Practice analysis](pilot/README.md) · [Page counts](pilot/results/pages.tsv)

**Proposed by Valery35.** ASTRA has prepared an exploratory comparison for discussion. There is no agreed partnership, registered experiment or official hidden-page score. The source of the lag comparison is [Voynich Swarm](https://github.com/Ayan-Bandyopadhyay/voynich-swarm).

The public [facts board](https://voynichswarm.com/facts) reports F-021, an excess of one-edit matches one line back over four lines back. F-042 and F-044 test the two Currier groups separately. Our proposed question is whether the pooled difference persists when exact copies are excluded from both comparisons and both lines offer equally many candidates of each relevant length.

|Public practice set|ZL|IT|
|---|---:|---:|
|One-edit excess, percentage points|2.96|3.08|
|Exclude exact matches on either line|2.60|2.41|
|Also balance candidate lengths and counts|1.95|1.35|
|Approximate 95% sheet interval for the last row|0.30 to 3.71|−0.15 to 3.00|

Only 30 of the 34 public practice pages supply eligible windows. The balanced analysis was added after the initial results. Its IT interval includes zero. The [stage 104 forecast](../../research/en/third.md) measures a different outcome. It cannot be used to validate these percentages.

The titles of P-L1-062 and K-135-open-1 on the [work board](https://voynichswarm.com/programs) indicate related work. Their detailed pages were unavailable during this review. An appropriate first step would be to ask about overlap, agree on paragraph boundaries and sheet assignment, then freeze one test for fresh material. [Source fingerprints](sources.tsv) identify the material consulted.

To rerun from the repository root with both [source files](../../data/README.md) already in data/

```sh
sh collaboration/swarm/pilot/check.sh data
```
