# Repeated sequences on folded sheets

[Русский](README.ru.md) · [BTTP’s observation](https://x.com/BTTP1605/status/2134585783352795342) · [Yale f56v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006185)

Independent ASTRA replication of public observations by [BTTP](https://x.com/BTTP1605), with follow-ups from [Alex Bouchard’s repository](https://github.com/alxbouchard/voynich-research/tree/718162ac949b85c81b750e18c725ccce730adf2b). No endorsement implied. All tests are retrospective. EVA strings are transcription units. The editions describe the same manuscript.

## What repeats?

We reconstructed 110 consecutive herbal faces from f1v through f57r (P2–111), skipping the lost f12. Pairing folios from the outside inward in quires I–VII gives 27 complete bifolia. Excluding f1/f8 because f1r is text-only leaves 26 with plants on every face. The 104 faces on these sheets form a subset of the 110. P numbers here apply to the early quires only. In [Stolfi’s interlinear files](historical_sources.tsv) 109 numbers agree, with p??? for f32v. [BTTP identifies P62 as f32v](https://x.com/BTTP1605/status/2134070536519205172).

For each face we collected ordered pairs of consecutive whole tokens within each line. We intersected all four sets without preselecting a phrase. Both ZL and the Takahashi web edition yield exactly two hits.

| Bifolium | P numbers | Pair shared by all faces |
|---|---|---|
| f10 + f15 | 19, 20, 27, 28 | `chol daiin` |
| f42 + f47 | 81, 82, 91, 92 | `chol chol` |

The longest consecutive runs of `chol` on the second sheet are 2, 2, 3, 2. A run of three supplies two overlapping pairs. At [f42r.20](https://www.voynich.nu/q06/f042r_tr.txt) Takahashi reads a second pair where ZL reads `chol shol`. Both have the pair on line 21. [Counts](pages.tsv) · [Sheets](sheets.tsv) · [Contexts](locations.tsv)

Both pairs occur on P28, 91, 105 and 110. Only on P110 do they overlap. It belongs to a third bifolium, f49 + f56. Compare [Takahashi](https://www.voynich.com/pages/f56v.htm) and the [1998 interlinear record](https://www.voynich.nu/q07/f056v_tr.txt).

```
f56v.15  otchol   chol chol daiin chotaiin
f56v.16  sokchol  chol chol daiin
```

These are the last two lines of quire VII. The words are approximately aligned on the scan. The commas in ZL’s `s,o,kchol` indicate uncertain spacing. Splitting them moves the second triple to word four without affecting the triple. Across all 110 pages this is the only triple repeated within a page in either edition. We found 11 repeated triple types in ZL and 17 in TT, including cross-page repeats. At [f47v.9](https://www.voynich.nu/q06/f047v_tr.txt), ZL and TT give `dain`. The older F reading gives `daiin`, adding a third instance. The adjacent repetition remains. [All repeats](repeats.tsv) · [Historical readings](historical_hits.tsv)

With whole recto/verso leaves kept together, we exhaustively reassigned partners inside each quire among the 26 eligible bifolia. Preserving each quire’s counts of AA, AB and BB pairings, 28,704,375 of 430,565,625 arrangements produced at least two sheets with any common pair (1/15). Without the Currier constraint the fractions are 6.94% ZL and 2.86% TT. This reference distribution describes alternative pairings only. It cannot date the binding or measure the probability of intentional writing. [Controls](controls.tsv) · [Eligible folio pairs](pairings.tsv)

## Other observations checked

- [Runs of three](https://x.com/BTTP1605/status/2133879213832995175) have `cthaiin` on opposite sides at f8v.8 and f47r.7. [Reordered forms](https://x.com/BTTP1605/status/2133901082657169634) occur on f9v, f15v and f16v. [A page turn](https://x.com/BTTP1605/status/2133910687810502678) connects `daiin qotchy qotor` at f10r.12 and f10v.5. On f10v it immediately precedes `chol daiin`.
- [Recto and verso](https://x.com/BTTP1605/status/2134070536519205172) each carry different totals on the two selected bifolia. Each recto has one `cthaiin`, each verso zero. The full P0 counts are 12 in ZL and 13 in IT, differing at f20v.6. Four instances precede a gap.
- [Gap initials](https://x.com/BTTP1605/status/2134092601976574321) replicate in newer files. Outside paragraph openers the first post-gap word begins with k/t/p/f in 0/614 ZL and 0/637 IT recorded gaps. Some starts are unclear. On the [263 strict pairs](paired.tsv) defined in [#23](https://github.com/alxbouchard/voynich-research/issues/23#issuecomment-7885570835), W1 versus W2 gives 0 versus 29. Both readings agree on both plain words, with one gap per line. Openers add exceptions at f28v.7 and f40r.8. A marked gap can have several causes.
- [Labels](https://x.com/BTTP1605/status/2134196612369088925) ending in `daiin` after removing spaces occur at f89r1.5 and f89v1.24. ZL gives 194 Lf loci and IT 195. We cannot confirm a shared denominator of 195. The verso reading varies between `opaldaiin` and `opal daiin`. Both have `ypal opal opaldaiin` at f58v.1.
- [Starred entries](https://x.com/BTTP1605/status/2134271210024497648) were approximated with same-panel paragraph starts in quire XX. We reproduced 4/5 following `qokl`, including two transitions on f111v. The control was 14/249 with agreement on `qokain`, versus BTTP’s 15/237. We did not independently tag every star. [Counts and locations](rules.tsv)
- [#32](https://github.com/alxbouchard/voynich-research/issues/32#issuecomment-7885670170) yielded 197/2,404 equal adjacent initials vs 343/1,763 two-line returns in ZL and 197/2,418 vs 338/1,777 in IT. We reproduced the raw counts only. See followup.py for exclusions.

## Model checks and the question in #25

[Alex’s V6](alex.tsv) uses the settings and separate A/B runs of ASTRA-500, seeds 301–330. [ASTRA-502](split502.tsv) uses group memory, four words, 10/1,000, seeds 501–512. We retained face IDs and unreadable positions. No generated book in either series produced a shared pair on all four faces of any eligible sheet. Adjacent lines shared some triple in 1/30 V6 and 8/12 ASTRA-502 runs (see the adjacent_lines_any_triple column). Check the manuscript structure separately from specific strings. Inputs and tokenization differ between series. These are exploratory diagnostics on reused data.

[Issue 25](https://github.com/alxbouchard/voynich-research/issues/25#issuecomment-7887906534) asks to split the prefix difference after n versus l in Currier B. Using the eligibility rule in [501](../../experiments/501-503/phase501/run.py), the denominator includes all eligible following words, including those with neither prefix. The two components add to the pooled difference in percentage points.

| Source | o | qo | pooled | repeated triple occurrences in B |
|---|---:|---:|---:|---:|
| ZL | +41.06 | +0.61 | +41.68 | 230 |
| IT | +41.21 | −0.56 | +40.65 | 198 |
| 502 mean | +38.94 | +0.07 | +39.01 | 239.42 |
| 502 seed 504 | +41.09 | +0.60 | +41.69 | 239 |

All 12 counts match the original run table. Seed 504 was selected after inspection. The model mean falls short of the ZL pooled control, so the component differences cannot settle the proposed mechanism. The matched seed still had zero qualifying bifolia. The 239 statistic concerns all Currier B pages, whereas f56v is Currier A.

## Rank and frequency

[leoffx](https://x.com/leoffx/status/2134656878689103919) asked about Zipf’s law. A reference frequency proportional to 1/rank has a log–log slope of −1. A least squares summary on ranks 10–200 gives −0.908 ZL and −0.883 IT on [plain lowercase P0 fields](zipf.tsv). On the 110 herbal faces, each parser has its own baseline. V6 has mean −0.649 against −0.858 and 502 has mean −0.671 against −0.863. [All slopes](slopes.tsv). This is a fixed-window description, without a power-law fit test. Shuffling tokens preserves every frequency and destroys much of the order. The curve alone cannot establish meaning.

## Reproduce

Python 3.11+, curl, run from this directory in a checkout. The sources are public. The [ZL and IT files](https://www.voynich.nu/transcr.html) are ZL3b and IT2a. BTTP names ZL3a and TT v0a in earlier posts. Our TT sample uses Takahashi’s HTML, whose version identity with v0a is unconfirmed. IT belongs to the same transcription tradition. [Source hashes](sources.tsv). Use a clean cache and compare hashes after download. The HTML parser reads displayed lines rather than the site's total word counters, removes the separate f49v label column and lowercases EVA. Four page totals initially differed on f26r, f34r, f41v and f49v. A second check uses IT. The baseline uses within-line windows, joining uncertain commas in ZL and treating gaps as boundaries between words. The additional 27-sheet check splits commas and forbids crossing gaps. Both yield the same two sheets.

```sh
python verify.py
python audit.py
python history.py
python rules.py
python followup.py
python zipf.py
# Review the hash-pinned upstream model fragments before running simulations.
python alex.py
python split502.py
python summarize.py
python verify.py
```

The V6 companion downloads the five source and parameter files plus REGLAGES.json needed by 502, verifies [hashes](model.sha256) before executing the selected functions and keeps them outside version control. The 502 replay imports the existing phase502 code in a temporary working directory. No change to either generator is required.
