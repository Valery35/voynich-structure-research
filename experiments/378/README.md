# ASTRA 376–378 · f96r

[DOI 10.5281/zenodo.25322921](https://doi.org/10.5281/zenodo.25322921)

[English](article.en.md) · [Русский](article.md) · [Interactive / Интерактив](https://astra-voynich.burblingblock8.chatgpt.site/378.html) · [Offline / Скачать](https://github.com/Valery35/voynich-structure-research/releases/tag/v1.0.5)

## Reproduction / Проверка

From this directory with Python 3.10+ and the standard library / Из этого каталога с Python 3.10+ без дополнительных библиотек

```sh
python3 run.py
python3 check.py
```

The analysis overwrites six derived TSV files here. The check verifies their published hashes and independently checks the atlas totals. The published sample freezes the paragraph and token selection from stage 376. Only hand codes 1–5 enter the analysis. Ambiguous pages such as f115r are excluded. Word IDs w plus digits preserve exact equality outside the vocabulary under study. To transform a local stage 376 token table run `python3 prepare.py /path/to/phase376/tokens.tsv`. The two transcriptions are readings of a single source. The calculations do not reproduce the original palaeographic or botanical classifications.

Расчет обновляет шесть производных таблиц TSV. Проверка сверяет их контрольные суммы и отдельно проверяет суммы в атласе. Выборка слов и абзацев зафиксирована на этапе 376. В расчет входят руки 1–5. Страницы с неоднозначной атрибуцией, включая f115r, исключены. За пределами исследуемой лексики одинаковые формы заменены одинаковыми кодами w с цифрами. Обе транскрипции описывают один источник. Атрибуция почерка и определение растения не выводятся из этих расчетов.

- [positions.tsv](positions.tsv) · Line position by bifolio / Позиции по пергаментам
- [q20.tsv](q20.tsv) · Selected paragraphs / Абзацы
- [parallels.tsv](parallels.tsv) · Agreed word sequences / Совпавшие последовательности
- [joint.tsv](joint.tsv) · Both faces / Обе стороны
- [herbal.tsv](herbal.tsv) · Herbal neighbours / Сходство в травнике
- [hands.tsv](hands.tsv) · All five hands / Пять почерков
- [catalog.tsv](catalog.tsv) · 30 label forms, 33 label addresses. H and Q20 count matching lines. I–IV count immediate neighbours ending in an, ain, aiin, aiiin when both flanks agree. The earlier section S selection included f58. Only 28 forms reach physical Quire 20. The other two are okos and otaldy. / 30 форм, 33 адреса подписей. H и Q20 считают строки. I–IV считают соседей с указанными окончаниями при согласии обоих соседей. Ранее в отбор по разделу S попал f58. В физической тетради 20 найдены 28 форм, исключения — okos и otaldy.

[Sources](../../data/README.md) · [Rights](../../NOTICE.md) · [Authorship](../../AUTHORS.md). Scans and details / Снимки и фрагменты — Yale University, Beinecke MS 408. IVTFF extracts / Выдержки — Takeshi Takahashi IT, René Zandbergen and Gabriel Landini ZL. [OpenITI Arabic comparator](https://github.com/OpenITI/0450AH/blob/master/data/0428IbnSina/0428IbnSina.QanunFiTibb/0428IbnSina.QanunFiTibb.Shamela0010706-ara1.completed), lines 16789–97, 17038–42, 18515–22, 19110–14, 19178–81, 18967–74. No translation or measured dose is claimed. Перевод и дозировки не установлены.
