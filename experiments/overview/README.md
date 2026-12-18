# ASTRA · Illustrated overview / Обзор рукописи

[English](../../research/en/overview.md) · [Русский](../../research/ru/overview.md)

The original stage 376 study counted paragraphs on 22 pages of Quire 20. Run `python experiments/overview/check.py` from the repository root. Output columns give reading, pages, paragraphs, median length, paragraphs with selected endings, expected count and paragraphs containing a label. The script starts from [paragraph counts](paragraphs.tsv), not the raw transcription. It distributes marked positions uniformly within each sheet, excluding uncertain positions. The median uses all slots.

В обзоре этапа 376 использованы 22 страницы тетради 20. Для пересчета выполните `python experiments/overview/check.py` из корня репозитория. Программа выводит транскрипцию, количество страниц и абзацев, медиану длины, количество абзацев с выбранными окончаниями, ожидаемое количество и количество абзацев с формой из списка подписей. Входные данные содержат показатели абзацев. Для расчета ожидания программа распределяет отмеченные позиции в пределах пергамента без учета неясных позиций. Медиана учитывает все позиции.

- [Triples / Тройки](triples.tsv) · [Counts by hand / Сравнение по писцам](check.tsv) — Lf, all
- [Avicenna and sheedy / Авиценна и sheedy](validation.tsv) — before, after
- [Stages / Этапы 422–432](../422-432/)
- [Yale MS 408](https://collections.library.yale.edu/catalog/2002046) · [Image credits / Источники снимков](images.tsv) · [Rights / Права](../../NOTICE.md)
