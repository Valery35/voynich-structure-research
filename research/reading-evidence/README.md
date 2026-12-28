# What we can read in the Voynich manuscript

**We can locate recurring groups of signs. Their meanings remain unknown.** EVA letters represent written shapes. A dot marks a division between forms in the transcription.

## Two lines containing chetar and arody

[Yale · Beinecke MS 408 · f40v.19](https://collections.library.yale.edu/catalog/2002046?child_oid=1006153)

![f40v.19](ms40v.jpg)

**f40v.19**　pchedy · **chetar** · ofair · **arody**

[Yale · Beinecke MS 408 · f116r.19](https://collections.library.yale.edu/catalog/2002046?child_oid=1006276)

![f116r.19](ms116r.jpg)

**f116r.19**　… qotain · **chetar** · qotar · ar · **arody** · chcthy …

An indented line closes the text beside the tall plant on f40v. Its parallel lies in the middle of the seventh starred entry on f116r. Only these two lines in the aligned corpus contain both forms. One intervening word becomes two. The line number 19 is modern.

[Yale · Beinecke MS 408 · f88v.4](https://collections.library.yale.edu/catalog/2002046?child_oid=1006233)

![f88v.4](crop88v.jpg)

In the upper row, between the curved red roots, the label reads **otar.arody**. Only one of 324 entries in Quire 20 contains both forms. In f116r no. 7, otar occurs on lines 18 and 20 and arody on line 19. The complete label does not recur there. Several drawings surround the label, so its precise referent is uncertain. The swollen roots on f40v lack the long bend seen on f88v.

The upper block f40v.1–12 shares four forms with the eighth entry on [f107v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006263). Line 26 contains oraiin, okaiin and oldy. Line 27 contains taraiin. Both original matches on f40v survive 10 of 18 possible page divisions. One picture per paragraph remains a hypothesis.

## The most stable pair

[Yale · Beinecke MS 408 · f90v1.7–11](https://collections.library.yale.edu/catalog/2002046?child_oid=1006237)

![f90v1.7–11](ms90v1.jpg)

[Yale · Beinecke MS 408 · f105r.14–16 · ★ 4](https://collections.library.yale.edu/catalog/2002046?child_oid=1006258)

![f105r.14–16 · ★ 4](ms105r.jpg)

The six shared forms are **aiin, daiin, oeey, okeeol, ol, yteody**. In the herbal, yteody occurs on line 7 and oeey on line 10. Their order reverses in the starred entry. A verbatim copy in the same order cannot account for this pattern.

Only this pair remained a mutual first choice through all eight single-line omissions and all six single-form omissions. This is a retrospective test. We have yet to establish a reference system, a plant name or a treatment.

## Why three matches on a page can mislead

[Yale · Beinecke MS 408 · f43v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006159)

![f43v](pic43v.jpg)

Two root systems share a page with three paragraphs. Lines 1–5 select f111r no. 2, lines 6–9 select f106v no. 9 and lines 10–16 select f103r no. 2. Only the middle pair survives in ZL and IT separately. Removing either olos or oteody breaks that match.

## How we tested the matches

We compared 246 herbal blocks with 324 starred entries. Each block and each entry selected its unique closest match in the other set. The choices agreed in both directions for 101 pairs. Of these, 30 survived separate readings in both transcriptions on fixed boundaries. We ran 392 single-form omissions and 888 single-line omissions.

In 999 controls, we rotated lines within each herbal page while retaining block lengths. The mean was 95.62 pairs. The upper-tail proportion with a plus-one correction was 0.148. The count alone offers little evidence for cross-references.

Each distinct form had weight log(571/(df+1)), where df counts blocks and entries containing it. We used cosine similarity. The main comparison retained forms agreed on the same line in [ZL](https://www.voynich.nu/data/ZL3b-n.txt) and [IT](https://www.voynich.nu/data/IT2a-n.txt). The register counts 109 agreed occurrences of otar, 11 of arody and 6 of chetar. This is a computational alignment. We inspected selected passages against scans, with no full visual audit of the register.

## Data and replication

Use Python 3, numpy and scipy. Run the following in this directory. The scripts download the transcriptions from voynich.nu and verify their SHA-256 digests.

    python check.py
    python follow.py
    python more.py
    python extra.py
    python pc.py
    python null.py

[audit101.tsv](audit101.tsv) · [omitLine.tsv](omitLine.tsv) · [dropword.tsv](dropword.tsv) · [occurrences.tsv](occurrences.tsv) · [pharmacy.tsv](pharmacy.tsv) · [splits.tsv](splits.tsv) · [ends.tsv](ends.tsv) · [rotation.tsv](rotation.tsv)

[Project page](https://astra-voynich.burblingblock8.chatgpt.site/readings.html) · [Русский](README.ru.md)
