# Do large plants share a model with the small drawings?

[Русский](README.ru.md) · [Assembly](../assembly/README.md) · [Data](cases.csv) · [Discussion with Kim][reply]

**On two of 56 eligible sheet faces, both pages drew all their top organ matches from P51.** Removing colour tags leaves only P21 meeting that condition. These observations cannot identify an artist or establish the direction of copying.

## Reading the comparison

We compared 134 large drawings with 239 small illustrations using [visual annotations from Kim Svedberg and GoblinDot][archive]. [Sheet P51](../assembly/sheets.csv) contains 86 small drawings on f100r, f100v, f101r and f101v. H1 on P51, H2 and H5 denote text hands under Lisa Fagin Davis’s model. Who drew the illustrations remains open.

| Sheet and hand | Page | Root | Leaves | Flowers or fruit | Without colour |
|---|---|---|---|---|---|
| P17 · H2 | [f33v][y33v] | 145 | 173 | 161 | 145 · 173 · 200 |
| P17 · H2 | [f40r][y40r] | 151 / 162 | 182 | 152 | 151 / 162 / 207 / 208 · 182 · 132 / 152 |
| P21 · H5 | [f41v][y41v] | 159 | 137 | 135 | P51 |
| P21 · H5 | [f48r][y48r] | 136 / 154 / 186 | 173 | 159 | P51 |

Slashes indicate tied candidates. The last column lists the three groups in the same order for P17 and gives the sheet-level outcome for P21. IDs follow the source archive. Removing colour added two root candidates outside P51 on f40r, numbers 207 and 208. All ties count.

**Checking the scans.** Three discs on f33v have radial details. Fragment 145 on [f101r][y101r] has a cluster of small rounded forms. The lobes on f33v have rounded tips, while 173 on [f101v][y101v] has jagged edges. Fragment 161 lacks the overlapping scales inside the large flower heads on f33v. Removing colour shifts the match to [200][y101b]. Scale, paint and a shared model could all affect resemblance.

## How unusual is this?

We compared each organ using weighted Dice similarity, giving rarer tags more weight. Tied candidates split a vote and missing matches scored zero. We examined pairs of pages on the same face of an unfolded sheet, averaging drawing scores on pages with multiple drawings.

Across **all five drawings on P17**, P51 received ten organ votes. In 30,000 random sets of five from the 22 H2 drawings the expectation was 10.09, one-sided p ≈ .59. This tests the vote total. It gives no p-value for finding two pairs among 56 faces. Pages are dependent, and P17 was selected after inspection. This is exploratory. The [replay code](replay.py) uses the published tags without fresh blind annotation.

## Why 98?

The comparison cycle uses 92 entries from Paris Latin 17848 and six from Paris Latin 17844. The Voynich subset has 95 sides or panels. Splitting f27r, f42r and f87v gives 98 drawings. [Kim’s sensitivity checks][fix] move f27r-a from first to eighth for entry 48 when the disputed leaf count is dropped. Removing animal tags on f25v also moves the reverse rank of entry 47 to eighth. For 55 previously aligned positions, Paris, Pavia (Aldini 211) and Wellcome 261 showed above-chance silhouette similarity. Matching H1 by ordinal position yielded little evidence of agreement (p from .257 to .268). The control correspondences were partly established using images.

## Oxford and the 1378 date

In [Canon. Misc. 408][ox], plant numbers and text addresses serve different purposes. Entry 25, *Antolla lupana*, on [f12r][o12] points to “fo. CV”. [Present f85r][o85] bears both CV and 85, with a matching name beside the right column. The difference of 20 leaves is verified at this point only. Its cause is unknown. See also [entry 38 on f18v][o18], [68 Spigonarda on f31v][o31] and [Marco Ponzi’s list][ponzi].

[The Bodleian][tei] dates the paper codex to the late fifteenth century (1490–1500). [Coxe, 1854, cols. 743–744][coxe] records Milan and October 1378 in the heading of a plague prevention text beginning on f124. The description includes the forms *Spango*, *Spangotis* and *Spanzotis*. The physician and patron remain to be identified. The public slide series omits f124. An Italian regimen beginning on f116 includes a chapter on bathing. A particular spa or a direct source for the Voynich manuscript cannot be inferred.

To check the four rows, run `python replay.py > results.csv` with Python 3.9+. The script downloads Kim’s ZIP and verifies its SHA-256. This new implementation of organ matching has not been run in this session. The table reports earlier calculations. The script does not replay the permutation tests or silhouette analysis.

## Contributors and next test

[Kim Svedberg and his AI assistant GoblinDot][kim] published an [ASTRA comparison][review] and a [sheet-depth analysis][depth]. [Kim proposes][proposal] selecting a reconstruction on one half of a gathering and predicting relationships on the conjugate leaves. Independent testing needs fresh cases and agreed rules in advance. The discussion is open. ASTRA is responsible for the results above.

Related work with [Alex Bouchard][alex] and [BTTP][bttp] is documented in the [independent annotation discussion][pilots]. They have not validated this analysis.

[kim]: https://github.com/Svedkim/Voynich-research-2026
[archive]: https://github.com/Svedkim/Voynich-research-2026/tree/820132e8ae2a1812ee92c73967575d778bd74744/EXPLORATORY/2026-12-26_HERBAL_98
[fix]: https://github.com/Svedkim/Voynich-research-2026/tree/820132e8ae2a1812ee92c73967575d778bd74744/EXPLORATORY/2026-12-26_HERBAL_98/Follow_up
[depth]: https://github.com/Svedkim/Voynich-research-2026/blob/820132e8ae2a1812ee92c73967575d778bd74744/EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md
[review]: https://github.com/Svedkim/Voynich-research-2026/tree/820132e8ae2a1812ee92c73967575d778bd74744/SCIENTIFIC_REASSESSMENT/ASTRA_COMPARISON_01
[proposal]: https://github.com/Valery35/voynich-structure-research/issues/6#issuecomment-8126544923
[reply]: https://github.com/Valery35/voynich-structure-research/issues/6#issuecomment-8129465685
[alex]: https://github.com/alxbouchard
[bttp]: https://github.com/BTTP1605
[pilots]: https://github.com/Valery35/voynich-structure-research/issues/5
[ox]: https://digital.bodleian.ox.ac.uk/objects/db2fade4-61ee-4a11-a894-19361c551eed/
[tei]: https://github.com/bodleian/medieval-mss/blob/master/collections/Canon_Misc/MS_Canon_Misc_408.xml
[coxe]: https://archive.org/download/CanoniciGreekAndLatin/Canonici-Greek-and-Latin.pdf#page=375
[o12]: https://iiif.bodleian.ox.ac.uk/iiif/image/21d60910-5fef-4ae9-aab8-7c88e6132597/full/1024,/0/default.jpg
[o85]: https://iiif.bodleian.ox.ac.uk/iiif/image/e87aaefb-5901-483e-a5e8-dbb576a044b6/full/1600,/0/default.jpg
[o31]: https://iiif.bodleian.ox.ac.uk/iiif/image/00e519e0-e661-44b3-85ce-714e39639ac4/full/512,/0/default.jpg
[o18]: https://iiif.bodleian.ox.ac.uk/iiif/image/5990430d-f79b-4e6b-b74d-ccdb9867075b/full/512,/0/default.jpg
[ponzi]: https://www.voynich.ninja/archive/index.php/thread-485.html
[y33v]: https://collections.library.yale.edu/catalog/2002046?child_oid=1006139
[y40r]: https://collections.library.yale.edu/catalog/2002046?child_oid=1006152
[y41v]: https://collections.library.yale.edu/catalog/2002046?child_oid=1006155
[y48r]: https://collections.library.yale.edu/catalog/2002046?child_oid=1006168
[y101r]: https://collections.library.yale.edu/catalog/2002046?child_oid=1006249
[y101v]: https://collections.library.yale.edu/catalog/2002046?child_oid=1006250
[y101b]: https://collections.library.yale.edu/catalog/2002046?child_oid=1006251
