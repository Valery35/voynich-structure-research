# Why did all 82 pairs agree? · Почему совпали все 82 пары?

[Stage 261, original notes in Russian](../../research/archive/S261.txt) · [Sources and transcription credits](../../data/README.md) · [Folio 17v](https://www.voynich.nu/q03/index.html#f17v)

Run from the root of the unpacked archive. Python 3, no downloads. / Из корня распакованного архива. Нужен только Python 3.

```bash
python3 experiments/261/pairs.py
```

| Reading / Версия | Word required / Только слово | Allow boundary / С границей |
|---|---:|---:|
| ZL 3b | 82/82 | 82/107 |
| IT 2a | 94/94 | 94/121 |

## Independent check

Try counting by hand before inspecting [the code](pairs.py). [The derived table](f17v.tsv) contains one row per eligible token in a single paragraph on f17v (stage 261, focus.tsv). The ending is an a, zero or more i signs, and n. The count of i signs is k. We excluded unreadable left neighbours and those with the same ending pattern. Within each transcription, equal positive left_id values denote identical left neighbours. Zero marks a line start here.

Take unordered pairs at least two lines apart with different left IDs. Count equal k values, first excluding zero IDs, then allowing them. Two starts cannot pair with each other. In ZL, the two entries with k = 1 are at the start of lines 17 and 19. The original filter removed both. This recount checks the arithmetic. An independent check of extraction requires going back to the transcriptions. Pairs reuse tokens and both readings describe the same folio.

**Can you reproduce the rows from the transcriptions?** Please report even a single differing row in [Issues](https://github.com/Valery35/voynich-structure-research/issues), with the transcription version, line, segmentation rule, observed counts and code if available. For a new test, name your folios and rules before counting. We welcome null results.

## Независимая проверка

Попробуйте пересчитать пары вручную до просмотра [кода](pairs.py). В [таблице](f17v.tsv) одна строка на каждую подходящую запись одного абзаца f17v из focus.tsv этапа 261. В окончании между a и n стоят ноль или больше знаков i. Их число обозначено k. Слева исключены неразборчивые соседи и слова с таким же типом окончания. Внутри каждой транскрипции одинаковые положительные left_id означают одинакового соседа слева. Ноль здесь означает начало строки.

Возьмите все неупорядоченные пары с разницей номеров строк не менее двух и разными left_id. Сосчитайте совпадения k сначала без нулевых left_id, затем с ними. Два начала строки друг с другом пару не образуют. В ZL обе записи с k = 1 стоят в начале строк 17 и 19. Исходный фильтр исключил обе. Скрипт проверяет арифметику. Для независимой проверки отбора нужны исходные транскрипции. Пары используют одни и те же записи, обе транскрипции описывают один лист.

**Получилась ли у вас такая же таблица из транскрипций?** Сообщите даже об одном расхождении в [Issues](https://github.com/Valery35/voynich-structure-research/issues). Укажите версию транскрипции, строку, правила разбиения, результат и по возможности код. Для нового опыта заранее назовите листы и правила. Отрицательные результаты тоже важны.

## Source check / Сверка с источниками

Place ZL3b-n.txt and IT2a-n.txt in one directory. The script checks the hashes in [inputs.sha256](../264/inputs.sha256), reads f17v paragraph lines 1–23 and compares the extracted rows with f17v.tsv. / Поместите оба файла в один каталог. Скрипт проверит контрольные суммы, прочтет строки 1–23 абзаца f17v и сверит отобранные записи с f17v.tsv.

```bash
python3 experiments/261/verify.py /path/to/transcriptions
```
