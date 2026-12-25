# Does the shape of a root predict oky or choky?

[Русский](README.ru.md) · [BTTP’s original question](https://x.com/BTTP1605/status/2136312588472619090) · [Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046)

BTTP suggests “extend” for `oky` and “coil” for `choky`. **All three matching pharmaceutical plant labels occur on the discovery page, [f99r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006246).** Both editions give `oky` at .4 and .24 and `choky` at .23. The remaining 164 ZL and 165 IT [Lf records](labels.tsv) provide no new instance. A record can span only part of a caption. The direct association has no independent replication sample here.

## What happens elsewhere?

[All exact occurrences](hits.tsv) · [Paired loci and original readings](paired.tsv) · [Section counts](summary.tsv)

|Edition|Records scanned|oky tokens / loci|choky tokens / loci|
|---|---:|---:|---:|
|[ZL 3b](https://www.voynich.nu/data/ZL3b-n.txt)|5,385|92 / 88|39 / 38|
|[IT 2a](https://www.voynich.nu/data/IT2a-n.txt)|5,215|102 / 98|39 / 38|

Matching by locus and taking the smaller count gives 87 and 37 respectively. Equal totals can hide different readings. Both editions attest the four zodiac cases, including `oky.ody` on f70v2.6. At f68r3.15 ZL gives `chky.oky`, IT gives `chdy.yky`. IT lacks the same locus ID for fRos.147. Paired IDs do not guarantee identical boundaries. This is a transcription census, with no claim of manual verification of every glyph.

## A weaker test using herbal pages

We scored the visible root or basal structure on each of the 129 herbal panels before joining the counts. The outcome is at least one exact token anywhere on that panel. No herbal label carries either word. Four pages with curling forms have `choky` in running text in both editions — [f14v.6](https://collections.library.yale.edu/catalog/2002046?child_oid=1006101), [f28r.4](https://collections.library.yale.edu/catalog/2002046?child_oid=1006128), [f50v.7](https://collections.library.yale.edu/catalog/2002046?child_oid=1006173) and [f56v.14](https://collections.library.yale.edu/catalog/2002046?child_oid=1006185). Compare [f14r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006100) and [f52r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006176), both curled without `choky`.

|Prediction|Matching shape|Other scorable shapes|Two-sided Fisher p|
|---|---:|---:|---:|
|Extension → oky, ZL|28/83|7/29|.485|
|Extension → oky, IT|30/83|9/29|.658|
|Curl → choky, both|4/19|9/93|.230|

**The apparent curl association is fragile.** Of 17 [unclear panels](by_shape.tsv), 7 have `choky` in ZL and 6 in IT. Comparing visible curls with all remaining panels gives 4/19 vs 16/110 in ZL (p=.495). [Removing mixed forms](test.tsv) gives 3/10 vs 9/93 (p=.091). A post hoc [control](strata.tsv) holds the number of positive panels fixed within ZL hand and [text length](exposure.tsv) bands of 50 slots (0–49, 50–99, …). The exact chance of four or more curled hits under random allocation within bands is .123 in ZL and .197 in IT. These exploratory tests share pages, and neighboring panels may be dependent. No translation follows.

## How to review or repeat

- [Shuffled plates](plates) from [Yale](https://collections.library.yale.edu/manifests/2002046). One AI-assisted visual pass with reduced, blurred images and no transcriptions shown while scoring. The question and f99r were already known. This is partial masking, without independent raters. Try scoring before opening the [key](key.tsv) or [results](visual.tsv). The key gives fractional horizontal crop limits. Yale 1006236 follows the eight lines of f90v2 despite the manifest label “90r”.
- [H](H.codes) gives one score per panel. [P](P.codes) covers all 16 pharmaceutical panels in 17 views (f101v split). Each line is a view, slashes separate rows, spaces separate apparent groups from left to right. The [233 groups](units.tsv) include unlabeled material and ambiguous boundaries. They cannot be treated as 233 identified plants or assigned one-to-one to labels. P7 is the discovery image. Its small forms are particularly hard to separate. Coverage follows ZL H/P, excluding incidental foliage elsewhere.
- E = conspicuous elongated projection, C = curl, loop or winding, M = both, O = neither, U = unresolved. Mixed forms enter both primary predictions. The judgments are qualitative. The initial hypothesis about verbs is broader than this visual proxy.
- Run `python audit.py` with SciPy here or supply a directory containing the two IVTFF files. [Input hashes](../bttp/sources.tsv) are checked. Periods, image breaks and locus boundaries delimit slots. Ligature braces and metadata are removed. Comma boundaries remain uncertain. [Sensitivity file](sensitivity.tsv) separates alternative readings, comma splits/joins and embedded substrings (including oky inside choky). No wildcard completion. Section codes follow IVTFF illustration type, not quire number.
