# ASTRA · Spacing / Промежутки

[English report](../../research/en/spacing.md) · [Русский отчёт](../../research/ru/spacing.md) · [Sources / Источники](../../data/README.md)

## Reproduce the transfer test / Пересчёт переноса

Use Python 3.10+ and NumPy (tested with 2.3.5). Place the original [ZL3b-n.txt](https://www.voynich.nu/data/ZL3b-n.txt) and [IT2a-n.txt](https://www.voynich.nu/data/IT2a-n.txt) in one directory without changing line endings. Run from this directory. The script checks SHA-256 digests.

Для Python 3.10+ и NumPy (проверено с 2.3.5) поместите оба оригинала по ссылкам выше в один каталог без изменения переводов строк. Запустите из каталога этого опыта. Программа проверяет SHA-256.

```sh
python transfer.py /path/to/ivtff > rerun.tsv
diff -u transfer.tsv rerun.tsv
```

[transfer.tsv](transfer.tsv) is the output of this script. Other tables are aggregate evidence from earlier experiments. This script reruns only the four-gap transfer scores and the new size control. Third-party scans and transcriptions are excluded.

[transfer.tsv](transfer.tsv) содержит результат программы. Остальные таблицы содержат сводные данные предыдущих экспериментов. Скрипт воспроизводит оценки переноса с четырьмя промежутками и новый контроль объёма. Сторонние сканы и транскрипции в комплект не входят.

## Method / Метод

Keep P0 lines with explicit or continuously tracked paragraph starts, hands 1A, 2B and 3B, and unambiguous lowercase strings separated by dots or commas. Reset at page and numbering gaps. Match by page, line and unspaced text. Count ch and sh as single signs. The train and test sets share no bifolios. AB trains on A. The target is the middle sign of five. Overlapping windows stay within a line. Each matching training occurrence counts once.

Использованы строки P0 с известным началом абзаца, руки 1A, 2B и 3B, однозначные записи со строчными буквами, точками и запятыми. На новой странице и после пропуска сбрасываем отсчёт. Сопоставляем страницу, номер строки и запись без пробелов. ch и sh считаем отдельными знаками. Обучение и проверка не имеют общих бифолиев. AB означает обучение на A. Скрываем средний знак из пяти. Окна могут перекрываться в пределах строки. Каждое совпадение в обучении учитывается один раз.

For K observed sign types, n matches on the four visible signs, c with the correct target, m matches also sharing all four gaps and r correct among those, use the following probabilities. A missing refined match falls back to p. Cases with n = 0 are excluded.

Обозначения в формулах. K — число типов знаков, n — число совпадений по четырём видимым знакам, c — число верных среди них, m — число совпадений ещё и по всем четырём промежуткам, r — число верных среди m. При m = 0 прогноз равен p. При n = 0 место исключается.

```text
p  = (c + 0.1) / (n + 0.1 K)
q  = (r + 3 p) / (m + 3)
q* = ((3 c + r n) / (3 + m) + 0.1) / (n + 0.1 K)
bits     = mean(log2(q / p))
adjusted = mean(log2(q* / p))
```

Positive values mean lower log loss. The adjusted calculation preserves total evidence weight. Matched and refined are mean target counts with n > 0 and m > 0. The B subsamples are drawn without replacement within each of 100 runs, using seed 136. Full_same_targets evaluates full training on the same eligible targets in each run. Percentiles describe variation between subsamples, not population confidence intervals. The two readings share windows.

Положительные значения означают снижение логарифмической ошибки. В adjusted сохраняется общий вес наблюдений. Matched и refined — средние числа целей с n > 0 и m > 0. В каждой из 100 выборок B окна отобраны без возвращения, начальное значение генератора 136. Full_same_targets оценивает полное обучение на тех же доступных целях каждого повтора. Процентили отражают разброс между подвыборками. Они не оценивают неопределённость для всей рукописи. Для обоих чтений использованы одни и те же окна.
