# ASTRA 265–283 · Evidence tables / Таблицы результатов

[English report](../../research/en/265-283.md) · [Русский отчет](../../research/ru/265-283.md) · [Sources / Источники](../../data/README.md)

Selected outputs, one or more TSV files per stage. The filename starts with the stage number. The reports link each observation to its table. These files support inspection of the results. They do not include the full analysis pipeline or manuscript images. Table 271 gives Yale image addresses and crop coordinates. The two shorter extracts 269-examples and 280-triple retain only the cited cases.

Выбранные результаты каждого этапа в формате TSV. Первое число в имени файла обозначает этап. Ссылки на таблицы стоят рядом с выводами в отчете. Здесь можно сверить результаты. Полный код всех опытов и изображения рукописи в подборку не входят. Таблица 271 содержит адреса снимков Йеля и координаты фрагментов. В выборках 269-examples и 280-triple оставлены только примеры из отчета.

## Checks / Проверка

Run from the repository root with Python 3.12. The first command checks selected published results offline. The second additionally recomputes counts.tsv from the output of the [stage 264 rebuild](../../experiments/264/README.md).

Из корня проекта с Python 3.12 первая команда проверяет избранные сводные показатели без сети. Вторая дополнительно пересчитывает значения counts.tsv после [сборки этапа 264](../../experiments/264/README.md).

```bash
python3 results/265-283/check.py
python3 results/265-283/check.py work/264/observations.tsv
```

In counts.tsv, both takes the smaller multiplicity in ZL and IT for matching page, line, hand, bifolio, base and k. The asterisk pools bases. Ø is the empty base. In 283-forward, a hit means a positive line count. In 283-roles, L denotes a label and P paragraph text.

В counts.tsv выборка both берет минимум повторов формы в ZL и IT при совпадении страницы, строки, руки, пергамента, основы и k. Звездочка объединяет все основы. Ø означает пустую основу. В 283-forward попадание означает положительное число строк. В 283-roles L обозначает подпись, P — текст абзаца.
