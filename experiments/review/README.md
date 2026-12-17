# ASTRA · External verification / Внешняя проверка

[Report](../../research/en/astra-1.md) · [Научный отчет](../../research/ru/astra-1.md) · [Loci / Строки](loci.tsv) · [284–421](stages.tsv) · [Sources / Источники](../../data/README.md)

## Reproduction / Воспроизведение

Use a clean Git clone. Record the SHA. Run from the repository root with Python 3.12, Git and Bash on Linux. No data downloads by the checker. The second run requires source files. A temporary copy holds all generated files.

Нужна чистая копия Git. Запишите SHA коммита. Запускайте команды из корня репозитория в Linux с Git, Bash и Python 3.12. Проверка работает без сети во временном каталоге. Вторая команда проверки требует исходных файлов.

```bash
git rev-parse HEAD
git status --short
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python experiments/review/check.py
python experiments/review/check.py --inputs /path/to/inputs
```

[IT2a-n.txt](https://www.voynich.nu/data/IT2a-n.txt) · [ZL3b-n.txt](https://www.voynich.nu/data/ZL3b-n.txt) · [OpenITI](https://github.com/OpenITI/0450AH/blob/master/data/0428IbnSina/0428IbnSina.QanunFiTibb/0428IbnSina.QanunFiTibb.Shamela0010706-ara1.completed) · [SHA-256](../421/inputs.sha256)

Place both IVTFF files under the supplied directory. For the optional Arabic check save lines 9048–19629 inclusive from the raw OpenITI file as book2.txt, preserving bytes. The OpenITI branch may change. The hashes identify the tested inputs. Missing book2.txt uses the supplied canon.tsv and prints Arabic excerpt: False.

В указанном каталоге должны лежать обе транскрипции. Дополнительная проверка арабского текста берет строки 9048–19629 включительно из файла OpenITI без изменения байтов. Ветка OpenITI может обновляться. Сверяйте контрольные суммы. Если book2.txt отсутствует, используется canon.tsv, а в конце выводится Arabic excerpt: False.

```bash
sed -n '9048,19629p' 0428IbnSina.QanunFiTibb.Shamela0010706-ara1.completed > book2.txt
```

## Coverage / Объем проверки

|Stage / Этап|Check / Проверка|Limit / Ограничение|
|---|---|---|
|1–264|Archive links, selected early tables, f17v recount / Ссылки, избранные таблицы, пересчет f17v|[Archive](../../research/en/stages.md) contains historical paths / В снимках есть старые пути|
|264–283|With IVTFF rebuild 264, compare six summary files, check intersection and selected totals / Из IVTFF пересчитываем 264, сверяем шесть таблиц, пересечение и отдельные итоги|Frozen split and paragraph metadata / Фиксированное разделение и разметка абзацев|
|284–421|[Index](stages.tsv) has 138 rows. archival-note is a historical excerpt only / 138 строк, archival-note означает только выдержку из журнала|The scope column applies to the specified test only. The excerpts are Russian working notes / Статус относится к указанной проверке, а не ко всем выводам этапа|
|340–346|With IVTFF rebuild six tables and check eight hand-transfer rows in [manual](manual.tsv) / Из IVTFF пересчитываем шесть таблиц и восемь строк переноса|Only models base and one, group all, hands 2 and 3. Threshold 0.5. Add one count per outcome. Reset at line breaks and missing positions / Только base и one, группа all, руки 2 и 3. Порог 0,5. Сглаживание по одному наблюдению на исход. Сброс при смене строки или разрыве|
|376–378|Rebuild six tables and verify hashes / Пересчет шести таблиц и сверка хешей|Frozen selection, no botanical validation / Фиксированная выборка без проверки видов растений|
|421|Rebuild 11 output tables. Optionally re-extract pairs, marked spans and Arabic formulas / Пересчет 11 таблиц, дополнительно извлечение пар, фрагментов и формул|Page assignments fixed. Two transcriptions of one source / Разметка страниц задана, две транскрипции одной рукописи|

[anchors.py](anchors.py) checks 27 selected cases per reading including one disagreement. The two rows for each locus are dependent. Filters discard intervening tokens only in the named projections. Opening checks match readable lowercase first tokens. A failed byte comparison requires inspection of input hashes, package versions and the actual difference. Passing the checks does not validate semantics or establish independent replication.

[anchors.py](anchors.py) проверяет по 27 выбранных примеров на чтение, включая одно разночтение. Две строки для одного места зависимы. В указанных проекциях промежуточные слова отбрасываются. Для начал учитываются первые слова из строчных букв EVA. При несовпадении байтов проверяйте хеши входов, версии пакетов и само различие. Успешный пересчет не подтверждает семантику и не заменяет независимую проверку.
