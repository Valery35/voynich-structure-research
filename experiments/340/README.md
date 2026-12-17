# ASTRA 340 · f112v

[English](report.en.md) · [Русский](report.md) · [Literature / Литература](sources.md) · [Data / Данные](../../data/README.md)

Place ZL3b-n.txt and IT2a-n.txt in the repository's data directory. From experiments/340 run the commands below with Python 3, pandas and numpy. The assertion checks the three opening lines in both transcriptions. Full token tables stay local. The supplied tables show the results without requiring the source files.

Поместите транскрипции в каталог data и выполните команды из experiments/340. Встроенная проверка сверяет три начальные строки в обеих версиях. Полные таблицы токенов остаются локальными. Сводные результаты доступны без установки.

```sh
python extract.py
python check.py
python echo.py
python leaf.py
```

[Scans / Сканы](https://collections.library.yale.edu/catalog/2002046) · Beinecke Rare Book and Manuscript Library, Yale University, MS 408. Image IDs 1006268 (f112r), 1006269 (f112v), 1006275 (f115v). See [NOTICE](../../NOTICE.md).
