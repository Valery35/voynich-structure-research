# ASTRA 467 · f77r

[English](../../research/en/467.md) · [Русский](../../research/ru/467.md) · [Sources](../../data/README.md)

Run in this directory with Python 3.10+ and the two IVTFF files. Run in a copy to preserve published outputs. Для проверки скопируйте каталог и выполните команды в копии.

```sh
curl -fLO https://www.voynich.nu/data/ZL3b-n.txt
curl -fLO https://www.voynich.nu/data/IT2a-n.txt
head -2 hashes.txt | sha256sum -c - && python3 study.py
```

CSV files use semicolons. P lines use the first alternative and split uncertain spaces. Only lower-case ASCII words enter counts. For L comparisons, join parts of the same inscription. Hands follow the file metadata directly. Scripts regenerate all CSVs except canon.csv, an extract by line number from source.url. hashes.txt also records the original Yale scans and Arabic text. Scans in docs/f77r are reduced views. See NOTICE.md.

* lines, labels, hits, matrix — readings and matches / чтения и совпадения
* pairs — 720 permutations, two labels assigned to each paragraph / перестановки подписей
* balance — hypergeometric probability of each observed count vector / вероятность конкретного распределения
* motif, hands, pages — adjacent words within lines, hand counts outside M3, section B comparison / пары, писцы вне M3, раздел купален
* picture, split, null.txt — shared strings, all splits, length-matched draws outside M3 (seed 467) / общие фрагменты, разбиения и выборки по длине

Tests are exploratory. Matched draws sample inscriptions without replacement within each draw. A replaces six labels, R replaces four. ZL and IT describe the same page. Варианты проверок выбраны после осмотра листа. Две транскрипции описывают один оригинал.
