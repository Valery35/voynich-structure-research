[English](README.md) · [Русский](README.ru.md)

# Elitropia and the sixteen herbs

The [1493 Venetian edition](https://archive.org/details/ita-bnc-in2-00001663-001/page/n11/mode/1up) describes Elitropia, including a test of marital fidelity. In the Italian editions of [1495](https://archive.org/details/ita-bnc-in2-00002233-001/page/n21/mode/1up) and [1496](https://archive.org/details/ita-bnc-in2-00000976-001/page/n11/mode/1up), the name survives in the list and the text on that very page starts with the second herb, nettle. Losing a whole leaf cannot explain this gap. Abridgement, a shared incomplete exemplar and censorship remain possible.

## Does the Voynich preserve the order?

On ff. 127v–128r of [Pavia, Aldini 211](https://www.internetculturale.it/jmms/cacheman/normal/MagTeca_-_ICCU/Biblioteca_Universitaria_-_Pavia/oai.www.internetculturale.sbn.it.Teca.20.NT0000.N.CNMD0000292373/260.jpg), we tentatively matched motifs to articles 1, 2, 4, 5, 12 and 10 in the [1571 edition](https://archive.org/details/hin-wel-all-00000182-001/page/n151/mode/1up). The reversed order of sage and mistletoe illustrates how related selections can differ.

We compared 16 provisional profiles with 134 drawings. The first uses Pavia f. 60v. The others depend on botanical interpretations of names. Each matching feature in the corresponding organ scores one point. Extra features carry no penalty. Fourteen profiles have tied leaders. The table shows one example per article.

|No.|Article|Best score|Tied leaders|Atlas example|
|---|---|---|---|---|
|1|Elitropia|5/7|2|f9v|
|2|Urtica|4/4|5|f25r|
|3|Virga pastoris|4/5|2|f53r|
|4|Chelidonia|3/5|15|f33v|
|5|Provincia|5/6|2|f47v|
|6|Nepta|3/5|16|f22r|
|7|Lingua canis|4/6|2|f37r|
|8|Iusquiamus|3/5|10|f37v|
|9|Lilium|4/5|5|f17r|
|10|Viscus quercinus|5/5|4|f17v|
|11|Centaurea|4/6|7|f9v|
|12|Salvia|4/5|5|f10r|
|13|Verbena|3/4|10|f20r|
|14|Melisophilos|4/6|8|f39v|
|15|Rosa|5/5|1|f54r|
|16|Serpentina|5/6|1|f14r|

Mistletoe scores 5/5 on f17v despite the apparent independent roots. On f54r, the thorn tag for the proposed rose belongs to the leaf field. These names remain hypotheses.

Three of 15 consecutive article pairs have leaders next to each other in the same direction in the drawing table. They occur at f37r–37v, f17r–17v and f9v–10r. Across 20,000 shuffles of article order the mean was 2.81 (p = .582). Dropping colour gave 5 versus 3.25 (p = .170). Swapping 6 and 7 as in the 1493 index gives 3 and 4 pairs respectively. **We found no convincing shared sequence.** The test uses input row order. The original binding remains unknown.

## Locating Mancinelli’s catalogue

The available excerpt of [Studi maceratesi, note 128](https://books.google.com/books?id=E4loAAAAMAAJ&dq=%22Mancinelli%22+%22catalogo+della+biblioteca%22+%22511%22) mentions an autograph catalogue in BCM 511. The [proceedings of the thirteenth conference](https://books.google.com/books?id=9EwbAQAAMAAJ&dq=Mancinelli+Memorie+511+166) explicitly identify this shelfmark as L. Mancinelli’s *Memorie*. Folio 166 is cited for population counts. It does not locate the catalogue.

[A regional study](https://books.google.com/books?id=r4loAAAAMAAJ&dq=Mancinelli+settemila+eclettico) dates Leonardo Mancinelli to 1562–1640 and describes an eclectic library of about seven thousand volumes. Twenty-two years after his death [Emidio Ferretti sought the opinion of the elders of Ascoli](https://www.archiviodistatoap.it/wp-content/uploads/2026/07/ASA-Archivio-segreto-anzianale.-Inventario-corretto.pdf#page=192) on acquiring the library offered by the family. Macerata, 25 April 1662, Archivio segreto anzianale, VII, II, 4.

The evidence links BCM 511 to Mancinelli. The catalogue’s date, coverage and correspondence with the sale remain unknown. We consulted bibliographic excerpts and an archival summary. We have no images of the catalogue or letter and no evidence connecting the collection to Voynich ownership or the Pavia cancellations.

## Two independent checks

[Kim Svedberg and GoblinDot](https://github.com/Valery35/voynich-structure-research/issues/6#issuecomment-8139199732) verified the file of ten directional calls. Five shared abstentions, five eligibility differences and no positive transfers leave contact unresolved. We propose measuring false positives on known cases of show-through first.

In [Alex Bouchard’s table](https://github.com/alxbouchard/voynich-research/issues/77#issuecomment-8139367177), 81 of 132 pairs passed both readings. We reproduced the ceiling of 40 per arm keeping Naples pages separate. The original study stopped before recognition. A separate pilot with 40 present and 40 absent targets remains a proposal.

[Beinecke MS 408 · Yale](https://collections.library.yale.edu/manifests/2002046) · [Kim Svedberg & GoblinDot · large.psv](https://github.com/Svedkim/Voynich-research-2026/blob/820132e8ae2a1812ee92c73967575d778bd74744/EXPLORATORY/2026-12-26_HERBAL_98/Voynich_98_Evidence.zip)

[Atlas](Atlas.jpg) · [CSV](comparison.csv) · [CSV − colour](without_colour.csv) · [GitHub](https://github.com/Valery35/voynich-structure-research/tree/main/research/elitropia)

To reproduce, run `python fetch.py` → `python run.py` → `python recount.py`.
