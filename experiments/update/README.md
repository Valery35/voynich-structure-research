# ASTRA 0.2.0 · Reproduction / Воспроизведение

[English report](../../research/en/update.md) · [Русский отчёт](../../research/ru/update.md) · [Tables / Таблицы](../../results/update/)

Linux, Python 3.12, g++ 14, curl, Bash, sha256sum. From the repository root / Из корня репозитория

```bash
python scripts/check.py
python -m pip install -r requirements.txt scikit-learn==1.8.0
bash experiments/update/run.sh 68 69 70 71
python scripts/check_update.py --rerun
```

**English.** The offline check uses the standard library. The shell command downloads missing [IVTFF](https://www.voynich.nu/transcr.html) ZL3b-n and IT2a-n and [Dante](https://www.gutenberg.org/ebooks/1012) into ignored work/update/data. To run offline place pinned ZL3b-n.txt, IT2a-n.txt and pg1012.txt there first. Hashes are in scripts/hashes.json and source.py. A different edition will fail validation. Do not substitute unchecked files. The runner writes under work/update and overwrites earlier generated files there. Pass a single stage number for a partial run. The final comparison requires all four stages. Tables for 60 and 67 are archival summaries only. No raw texts or scans are included.

**Русский.** Автономная проверка использует стандартную библиотеку. Команда Bash загружает недостающие файлы [IVTFF](https://www.voynich.nu/transcr.html) и [Данте](https://www.gutenberg.org/ebooks/1012) в исключённый из Git каталог work/update/data. Для расчёта без сети заранее поместите туда ZL3b-n.txt, IT2a-n.txt и pg1012.txt. Контрольные суммы указаны в scripts/hashes.json и source.py. При несовпадении редакции проверка остановится. Запуск обновляет сгенерированные файлы в work/update. Для одного этапа укажите только его номер. Итоговое сравнение требует все четыре расчёта. Для 60 и 67 опубликованы только сводные данные. Исходные тексты и сканы исключены.

## Methods / Методы

- **68** · Six disjoint blocks of 61,531 letters each. Baseline toggles on a. The table error maps r to the code for n, state errors flip 5% of probes, sync omits 1% of letters and their actions, delete preserves actions, instruction changes the trigger to o on alternate spans. Columns of conflicts.txt give transcription, hand, transitions, minimum local errors, ey and edy counts after edy plus qoke.
- **69** · B represents a and one of i, l, g. Context uses two signs on either side within the gap, backing off to one then trigger count. Three training and three test blocks per input. The cipher is simulated. Uppercase codes are arbitrary. Manuscript C/H mean ch/sh.
- **70** · Direct parity selects edy for odd words. Merge adds the a/i collision. Guard closes after a complete letter code at four or more signs or upon y. Controls preserve word slots for letter and bigram shuffles. The latter uses a randomized Euler traversal. Frozen permutes only non-e letters. Repeated spacing rows share the same continuous stream.
- **71** · Marker likelihood 0.98 for the matching length class. ey/edy/eody correspond to residues 0/1/2 in the ternary trial. The raw model collapses each marker and allows other codes to occupy one or two signs with equal weight. Geometric prior with parameter 0.25, lengths 1–20. Sum over partitions, call the highest-scoring sixth of raw positions, exclude 12 positions at either edge of each 500-unit synthetic chunk or readable manuscript span. The mask retains marker locations. Separate imputation uses other labels and tests even and odd bifolios in turn. Losses are in bits.

В опытах 68–71 использованы шесть непересекающихся блоков по 61 531 букве. Для сравнения перемешаны слова, буквы и порядок соседних пар с сохранением их частот. Выбранные таблицы этапа 60 ранее подгонялись по части статистик. Маркеры заданы экспериментатором. В conflicts.txt указаны чтение, рука, число переходов, минимум локальных ошибок и количества ey и edy после edy и qoke. В опыте 69 для прогноза взяты три блока обучения и три блока проверки. В 70 повторные разбиения одного потока зависимы. В 71 перебираются разбиения на слова длиной 1–20 с геометрическим весом и вероятностью совпадающей формы 0,98. В сплошной строке отмечается шестая часть позиций с наибольшим весом. С каждого края участка отброшены 12 позиций. Проверка скрытых форм выполняется отдельно на чётных и нечётных бифолиях.
