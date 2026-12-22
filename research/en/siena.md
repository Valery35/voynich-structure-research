# One physician, two patients and three spas

How did a fifteenth-century physician choose a spa? Two adjacent opinions by Ugo Benzi trace the decision from a case history to a particular spring. Sienese records show who hoped to profit from visiting patients. Together they help us test a proposed use for the Voynich manuscript.

## 01 · What Carlo Malatesta was prescribed

In [opinion XVII][a] of the 1518 Venice edition, Benzi responds to a report sent by Agostino Santucci. Carlo had suddenly lost movement on his left side 35 days earlier. Fever affects the timing of treatment. Once it subsides, a dry bath is an option. Benzi names the spas only for the [final stage of treatment][b].

> Et conferunt in fine balnea sulfurea et aluminosa sicut balnea sancti Philippi et Petreoli et similia.

“Towards the end, sulphurous and alum baths are beneficial, such as those of San Filippo and Petriolo and others like them.” The words *et similia* leave room to choose another spring with similar properties.

## 02 · Who got fifteen days at Corsena?

In [opinion XVIII][c] a different patient gets an explicit order of preference. San Filippo comes first, then Petriolo. If neither is accessible, Benzi suggests fifteen days at Corsena. Reading straight through the page break could easily give Carlo someone else’s prescription.

In [1436][d] Carlo Malatesta and two unnamed physicians received safe conduct for a visit to San Filippo. [Benzi’s biography][e] dates the consultation to 1438. Carlo of Pesaro is a plausible patient. [His namesake from Rimini][f] died in 1429. The safe conduct cannot establish whether the journey took place or identify Benzi and Santucci as the companions.

## 03 · What the Benzi family kept

[The inventory of Benzi’s sons’ books dated 20 December 1468][g] describes a small unbound parchment collection on mineral and artificial baths by Ugolino da Montecatini, Gentile da Foligno and others. The library also held *Circa instans*, Dioscorides and works on astronomy. These disciplines shared a library. Whether they ever shared a single volume remains open.

## 04 · Who wanted to open a spa?

On [22 June 1412][h] master Francesco di Gionta and provision dealer Bartolomeo Turellini offered to restore the baths of Sant’Ansano a Dofana at their expense. They proposed to build a covered bath and channels within two years. They asked Siena for 25 years of fee collection and exclusive rights to sell provisions, offering the city 25 lire a year.

A possible match is a master mason who worked on the [cathedral bell tower][i] in 1404/05 and [checked waterworks accounts][j] in 1406. The name and skills fit. The title *magister* alone establishes neither identity nor medical training.

## 05 · What became of the venture?

Didier Boisseuil gives 15 years in his [financial chapter][k], while the petition reads XXV. He [questions the project’s completion][l] but describes a revival in his [site entry][m]. [Fiscal references in 1440 and 1442][n] and [buildings recorded in 1445][o] trace the site’s later history. The Malena [flooded it in 1475][p]. We found neither a concession award naming the two partners nor their accounts. Profitability remains unknown.

## 06 · Testing the Voynich hypothesis

At San Filippo [showers are documented by 1425][q]. The outlets above the figures on [f77r][r] invite comparison. Identifying a specific spa would require a contemporary plan with matching connections. Even the [mandatory handover of a book by a manager in Lucca in 1469][s] documents record keeping without establishing the contents of a medical manual.

Both ZL3b and IT2a record **okaiin** five times on f113v.22. Two pairs flank a single occurrence. On f78r.7 **qokedy** follows the pattern “pair — dal — pair”. Rates per thousand retained tokens show how the baseline changes between quires.

| Transcription | Quire | Tokens | qokedy / 1000 | okaiin / 1000 |
|---|---|---:|---:|---:|
| ZL3b | XIII | 5809 | 27.72 | 5.51 |
| ZL3b | XX | 9144 | 6.56 | 10.39 |
| IT2a | XIII | 6773 | 24.21 | 4.87 |
| IT2a | XX | 10671 | 5.72 | 8.81 |

We counted only lowercase alphabetic tokens separated by dots in running text after removing markup. Both transcriptions describe the same manuscript. The frequency contrast survives the change of transcription. Repetitions alone cannot identify a dose, duration or plant.

**Conclusion.** Physicians could select a procedure, time it and substitute another spa. A reference book would be useful for those decisions. We found no direct link between MS 408 and Benzi, the Sienese partners or fertility treatment. The next test is to predict clusters on previously unexamined folios while accounting for each form’s frequency within its quire.

[Data and script](https://github.com/Valery35/voynich-structure-research/tree/main/data/siena-1412) · 58 working entries from Ristori, pp. 35–37, numbered by us. Run `python3 counts.py` in the data directory to reproduce the counts.

[a]: <https://archive.org/details/b14584645_0002/page/n290/mode/1up>
[b]: <https://archive.org/details/b14584645_0002/page/n292/mode/1up>
[c]: <https://archive.org/details/b14584645_0002/page/n293/mode/1up>
[d]: <https://books.openedition.org/efr/305#para-10>
[e]: <https://www.treccani.it/enciclopedia/ugo-benzi_(Dizionario-Biografico)/>
[f]: <https://www.treccani.it/enciclopedia/carlo-malatesta_(Dizionario-Biografico)/>
[g]: <https://archive.org/details/rivistadellebiblioteche15/page/n54/mode/1up>
[h]: <https://books.openedition.org/efr/310#para-189>
[i]: <https://archive.org/details/documentiperlast02mila_0/page/n33/mode/1up>
[j]: <https://archive.org/details/lefontidisienaei02barg/page/n317/mode/1up>
[k]: <https://books.openedition.org/efr/306#para-20>
[l]: <https://books.openedition.org/efr/303#para-10>
[m]: <https://books.openedition.org/efr/310#para-182>
[n]: <https://books.openedition.org/efr/310#ftn227>
[o]: <https://books.openedition.org/efr/307#ftn33>
[p]: <https://books.openedition.org/efr/310#para-195>
[q]: <https://books.openedition.org/efr/304#para-7>
[r]: <https://collections.library.yale.edu/iiif/2/1006212/full/580,/0/default.jpg>
[s]: <https://books.openedition.org/efr/311#para-123>
