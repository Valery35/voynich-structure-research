# Result tables · Таблицы результатов

[Stages 265–283 · Этапы 265–283](265-283/)

UTF-8, tab separated. Fractions use a decimal point. A blank can mean that the statistic does not apply. The linked paths are relative to this directory.

Формат UTF-8, разделитель — табуляция. Дробные числа записаны через точку. Пустое поле может означать, что показатель не применяется. Ссылки отсчитываются от этого каталога.

## Recomputed in this edition · Пересчитаны для выпуска

| Stage · Этап | Tables and keys · Таблицы и обозначения |
|---|---|
| [31](31/) | scores, spacing, transfer. For A/B transfer use pair=1 and ver=ZL. For the two-way model use state2. Перенос A/B — pair=1 и ver=ZL, два автомата — state2. |
| [41](41/) | boundary and tests. Main paired ranking uses prefix=d, ctrl=main, rule=left/right. Выбор из двух мест — prefix=d, ctrl=main, rule=left/right. |
| [42](42/) | letters, predictions, split. precision is the fraction of occurrences at token starts, coverage the fraction of tokens opened by the letter. precision — доля начальных среди вхождений, coverage — доля записей с этим началом. |
| [43](43/) | summary, profiles, comparisons, permutation, after_y. full allows line wraps in continuous segments. trim6 rematches interiors after dropping six positions at either end. full допускает перенос внутри участка. trim6 заново сопоставляет середины с отступом шесть. |
| [44](44/) | scores, extra, synthetic_scores, key_trials, process, factor, replica_stats, seeds. The chart uses metric=order and lag=1. process is the first whole-token attempt, factor is the two-step model. Для графика взяты metric=order и lag=1. process — начальная модель целых записей, factor — модель из двух шагов. |

## Archived summaries · Архивные сводки

[16 · Spelling / Написания](16/broad.tsv) · [23 · Leaves / Листы](23/results.tsv) · [33 · Grid / Сетка](33/scores.tsv) · [36 · Repeats / Повторы](36/repeats.tsv) · [37 · Ink / Чернила](37/direction.tsv) · [38 · Transfer / Перенос](38/transfer.tsv)

These six tables come from the earlier exploratory runs. This edition does not include their full pipelines or independently repeat image annotations. They are excluded from the automated recomputation. Several analyses reuse the same pages. Reported corrections for multiple tests apply only to their stated comparisons.

Эти шесть таблиц взяты из ранних опытов. Программы их полного пересчёта и повторная разметка изображений не входят в выпуск. Автоматический пересчёт их не затрагивает. В ряде опытов повторно используются те же страницы. Поправки на множественные проверки действуют только для указанных сравнений.

## v0.3.0 · [Stages 72–104](../research/en/third.md) · [Этапы 72–104](../research/ru/third.md)

[Selected earlier tables](third/) · [Counter and line tests](lines/) · [Practice pilot](../collaboration/swarm/pilot/results/)

The numbered exports in third/ document selected observations. Stage 82 compares the starting-letter baseline with visibility of the suffix and the rest of the line. Stage 87 changes the shuffle scope from sheet to page. Stage 96 gives an additional fixed-mask run for gaps of at least six binary choices. Its p column does not adjust for selecting mask 9. Stage 100 compares simulations using the main discrepancy measure, where lower is closer. Stage 101 reports direction counts and synthetic ground truth. The flagged positions on real pages have no known truth labels. Stage 102 counts complete products of observed variants by hand. See the [rerun guide](../experiments/lines/README.md) for the seven tables in lines/.

В third/ собраны отдельные результаты ранних опытов. Этап 82 сравнивает базовый прогноз первой буквы с подсказками из остатка записи и строки. На этапе 87 меняется область перестановки с пергамента на страницу. На этапе 96 приведён дополнительный расчёт для промежутков длиной от шести двоичных решений. Столбец p не учитывает выбор маски 9. В таблице этапа 100 меньшая основная ошибка означает большее сходство. На этапе 101 указаны направления чтения и известные ответы для искусственного примера. Для реальных отметок правильные ответы неизвестны. На этапе 102 подсчитаны полные наборы вариантов у разных рук. Семь таблиц в lines/ описаны в [инструкции пересчёта](../experiments/lines/README.md).
