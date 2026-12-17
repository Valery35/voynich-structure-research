# ASTRA 275 · Three copies of a table / Три копии таблицы

Run `python experiments/275/check.py` from the repository root with Python 3 and NumPy, without optimization. This replays 35 scenarios × 5,000 trials with seed 27503 and checks the [published table](../../results/265-283/275-simulation.tsv). It starts with the 299 ordered Canon rows selected at stage 274, projected to the pair index and split flag. It does not repeat the extraction from Arabic. The six edge indices refer to the zero-based pairs in E. The first two encode the true oppositions. Of three partitions into two pairs, the method chooses the unique minimum sum of normalized co-occurrences. Missing labels and ties count as failures.

Для проверки запустите `python experiments/275/check.py` с NumPy без оптимизации. Вход — 299 строк из выборки «Канона» этапа 274 в исходном порядке. Сохранены номер пары в массиве E (с нуля) и часть выборки (0 — 161 статья, 1 — 138 статей). Первые две пары задают исходные противоположности. Из трех разбиений выбирается единственный минимум суммы нормированных частот совместной встречаемости. Ничья или отсутствие метки считаются неудачей. Скрипт воспроизводит имитации, извлечение из арабского текста в проверку не входит.

[Method](../../research/en/265-283.md) · [Методика](../../research/ru/265-283.md)
