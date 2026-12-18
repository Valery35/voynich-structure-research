# Collaboration with Voynich Swarm · proposal

[Русский](README.ru.md) · [ASTRA](../../README.md) · [Practice analysis](pilot/README.md) · [Page counts](pilot/results/pages.tsv)

**Proposed by Valery35.** ASTRA has prepared an exploratory comparison for discussion. There is no agreed partnership, registered experiment or official hidden-page score. The source of the lag comparison is [Voynich Swarm](https://github.com/Ayan-Bandyopadhyay/voynich-swarm).

In [F-021](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/389), Voynich Swarm compared the frequency of one-edit matches one line above and four lines above. The team tested Currier A ([F-042](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1088)) and Currier B ([F-044](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1366)) separately. ASTRA tests whether the pooled difference persists when exact copies are excluded and both lines offer equally many candidates of each relevant length.

|Public practice set|ZL|IT|
|---|---:|---:|
|One-edit excess, percentage points|2.96|3.08|
|Exclude exact matches on either line|2.60|2.41|
|Also balance candidate lengths and counts|1.95|1.35|
|Approximate 95% sheet interval for the last row|0.30 to 3.71|−0.15 to 3.00|

Only 30 of the 34 public practice pages supply eligible windows. The balanced analysis was added after the initial results. Its IT interval includes zero. The [stage 104 forecast](../../research/en/third.md) measures a different outcome. It cannot be used to validate these percentages.

Two proposals address K-135-open-1. [P-L1-062](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1485) considers scribal hand, line position and word boundaries. [P-L1-063](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/pull/1500) examines how fixing word lengths affects the shuffle test. The [authors’ ledger](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/f0c158cc6cffd4cf17d127060427cac55e1a0343/ledger/ledger.jsonl) records both as step_proposed. [Five entries with line numbers](register.tsv) · [Original source fingerprints](sources.tsv).

To rerun from the repository root with both [source files](../../data/README.md) already in data/

```sh
sh collaboration/swarm/pilot/check.sh data
```
