# ASTRA-264 · Record model / Модель записей

[English report](../../research/en/astra-1.md) · [Русский отчёт](../../research/ru/astra-1.md) · [Sources / Источники](../../data/README.md)

## Offline check / Проверка без сети

```bash
python3 experiments/264/check_archive.py
```

From the project root, this standard-library check verifies both indexes and the presence of the 264 linked notes. It weights each hand’s accuracy by its observation count in [workshop.tsv](../../results/v1/workshop.tsv). For field → copy the published figures are ZL 69.7% → 67.2% and IT 69.3% → 66.2%. This checks the published summaries. Rebuilding the models from transcriptions requires the steps below.

Запустите команду из корня проекта. Скрипт проверит оба указателя и наличие заметок по 264 этапам. Затем он вычислит среднюю точность с весами по числу наблюдений для каждого почерка. При переходе от field к copy получаем ZL 69,7% → 67,2% и IT 69,3% → 66,2%. Для этой сверки итогов достаточно стандартной библиотеки Python. Полный пересчет этапа по транскрипциям описан ниже.

## Rebuild stage 264 / Пересчет этапа 264

From the repository root / Из корня репозитория

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r experiments/264/requirements.txt
bash experiments/264/run.sh
for name in validation workshop by_sheet repeat_test label_test sensitivity
do
  cmp "work/264/$name.tsv" "results/v1/$name.tsv" || exit 1
done
```

## English

Use Python 3.12, Bash, curl and sha256sum. The script downloads ZL and IT to work/ if absent, verifies the digests and regenerates files under work/264/. Save any local edits there first. Open atlas.html locally or query astra.sqlite. Paragraphs and sheet assignments are frozen inputs. The validation split holds out whole bifolios. The two readings are correlated. Stage 264 uses the IVTFF page hand metadata and replaces ambiguous tokens with ?. Earlier experiments may use different filters and hand assignments.

## Русский

Нужны Python 3.12, Bash, curl и sha256sum. Скрипт загружает отсутствующие ZL и IT в work/, сверяет контрольные суммы и заново создаёт файлы в work/264/. Предварительно сохраните собственные правки в этом каталоге. Откройте atlas.html локально или выполните запрос к astra.sqlite. Границы абзацев и привязка пергаментов заданы входными таблицами. Пергамент целиком относится к одной части выборки. Два чтения зависимы. Этап 264 использует атрибуцию руки со страницы IVTFF и заменяет неоднозначные токены знаком ?. В ранних опытах фильтры и атрибуция могут отличаться.

```sql
SELECT tag, page, line, word, field, k
FROM observations
WHERE page = 'f76r' AND line BETWEEN 51 AND 56
ORDER BY tag, line, seg, i;
```

k counts EVA i signs. ordinal_hypothesis is a speculative mapping. Links represent spelling matches. / k считает знаки i в EVA. ordinal_hypothesis задаёт пробную шкалу. Связи отражают совпадения написаний.
