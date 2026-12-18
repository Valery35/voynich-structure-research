# ASTRA 433 · Zodiac labels, bathing scenes and the final quire

[Русский отчет](report.md) · [Guide](../../research/en/overview.md#folio103)

Run `python test.py /path/to/ivtff > results.txt` from this directory with IT2a-n.txt and ZL3b-n.txt. [Input hashes and counts](results.txt) identify the versions. The [script](test.py) uses the Python standard library.

We selected 299 zodiac labels (Lz), 110 bathing labels (Ln, Lt), 792 bathing text lines (P) and final-quire paragraph lines through f116r, excluding f115r because of uncertain hand attribution. Across the two transcriptions 1,038 final-quire line addresses match. Uncertain forms break sequences. The primary analysis drops tokens with uncertain spaces. A second run splits on commas.

[Matches](matches.tsv) distinguish running text B from labels L. The pair otaiin otain recurs at f72r1.9, f78v.31 and f106v.29. The bathing occurrence is in running text. No shared pair spans the two label samples and the final quire. Shuffling within running lines 5,000 times yielded at least the observed number of shared pairs in 326 IT and 317 ZL trials, rising to 897 in ZL when splitting on commas.

[Shared forms](shared.tsv) require both readings to place a form at a common line address in each of the three samples. Seven [final-quire lines](lines.tsv) include three or more of these twelve forms. A dash denotes no shared forms. Only f103v.35 has four. The labels group by zodiac wheel as oty and otaly (f70v2.5 and .15), okeey and okedy (f72v1.25 and .28). They regroup by bathing page as oty and okeey (f75v.28 and .51), otaly and okedy (f84r.47 and .4).

Three possible sets of four forms admit two disjoint pairs on distinct zodiac wheels and a different partition on two distinct bathing pages. We tested all three. Each distinct shared form in a line contributed one slot. We shuffled the forms between slots on the same final-quire page, allowing duplicates within lines. In 29 of 5,000 trials at least one line contained a qualifying set. This exploratory comparison was chosen after seeing the example. It does not account for other patterns considered. A page may depict several scenes. No procedure, date or translation has been established.
