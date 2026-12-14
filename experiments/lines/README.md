# Stages 103–104 · Этапы 103–104

[English report](../../research/en/third.md) · [Русский отчёт](../../research/ru/third.md) · [Results](../../results/lines/) · [IVTFF](../../data/README.md)

From the repository root / Из корня репозитория

```bash
python3 -m pip install -r requirements.txt
python3 experiments/lines/run.py
python3 scripts/check.py
```

## English

Use Python 3.12 and the pinned NumPy. The runner calls the existing source preparation script, which downloads missing IVTFF files with curl, checks their hashes and rebuilds token tables. For offline use, supply both original files in data/. The runner regenerates work/lines/ and compares seven aggregate TSVs with results/lines/ using absolute tolerance 1e−10 for numbers. The repository excludes raw inputs, intermediate text and individual predictions. Different NumPy or BLAS builds can affect exact numerical reproducibility.

The inherited sample excludes fRos and both sides of f76, f83, f106 and f113 after earlier exploration. Retain alphabetic tokens forming one uninterrupted run starting at position 1. This can leave a readable prefix. The two rebuilt input tables are hash checked. Group validation by quire Q and bifolio B. Both faces and paired leaves stay together. This split checks model transfer after earlier exploration of the same public material.

**Counters.** Seven ordered sets of four forms in counters.py represent 00, 01, 10 and 11. Reset at page and hand boundaries. Given the previous observed state and target family, predict one step using fixed rules or the best training cycle among six directed cycles, two for Gray order. The baseline uses training frequencies by hand and family. Refit after each of 1999 permutations within page, hand and family. In stats.tsv the null bands describe shuffled scores. oneBit accepts either of two transitions. changes conditions on a known change. shared tests switches between families. Only the main prediction study is rerun here.

**Line composition.** Keep at least six tokens. Each observed line contributes equally. Split after floor(n/2). Measure q at token start, d anywhere, ee and ii including longer runs. Ridge regression uses training-only standardisation, penalty 20, fitted intercept and predictions clipped to [0,1]. Earlier page rates for the same hand use ten pseudo-observations with rates (0.15, 0.35, 0.15, 0.10). For next-line tests require consecutive numbers. In forecast.tsv gain_percent is the relative decrease in mean squared error. The lo and hi columns bracket the absolute decrease from 4999 resamples of sheet groups with predictions fixed. Overlapping training folds limit precision. nextExcludePair uses other lines outside the pair. nextOthers includes the predictor line in the page average.

**Controls.** tests.tsv uses 1999 permutations of whole tokens within each page and hand separately for first, interior and final positions. For line labels use the largest (count − np)/√(np(1−p)), with p = (page count + 0.5)/(page tokens + 1) for the same hand. Shuffle labels within page and hand. In joint.tsv keep the two readings paired over common lines and require all four labels to agree at every position of a cross-hand match. lags.tsv compares mean products of page-centred rates against 1999 permutations of intact lines on a page (0) or within six-number ranges (6). Tails include +1. These exploratory tests have no global multiple-comparison correction.

## Русский

Нужны Python 3.12 и версия NumPy из requirements.txt. Скрипт подготовки загружает отсутствующие файлы IVTFF через curl, сверяет хеши и восстанавливает таблицы записей. Для работы без сети положите оба оригинала в data/. При запуске обновляются файлы work/lines/. Семь итоговых таблиц сравниваются с results/lines/ с абсолютным допуском 1e−10 для чисел. Исходные транскрипции, промежуточный текст и индивидуальные прогнозы в выпуск не входят. Сборка NumPy и BLAS может влиять на точность воспроизведения.

После предыдущих поисковых опытов исключены fRos и обе стороны f76, f83, f106, f113. Оставлены буквенные записи, образующие непрерывный участок с позиции 1. Иногда это только читаемое начало строки. Проверяются хеши обеих восстановленных таблиц. При разбиении по тетради Q и бифолию B обе стороны парных листов остаются вместе. Проверяется перенос модели после предварительного изучения тех же открытых материалов.

**Счётчики.** В counters.py семь четвёрок форм соответствуют 00, 01, 10, 11. На границах страницы и руки начинаем заново. По предыдущему наблюдению и известному семейству цели предсказываем один шаг по фиксированному правилу или лучшему из шести циклов на обучении. Для кода Грея доступны два направления. База использует частоты у писца в семействе. Повторяем обучение при каждой из 1999 перестановок внутри страницы, руки и семейства. В stats.tsv интервалы относятся к перестановкам. oneBit допускает два исхода, changes предполагает известную смену формы, shared проверяет переходы между семействами. Здесь пересчитывается основная проверка прогноза.

**Состав строки.** Оставляем строки от шести записей с равными весами. Левую половину округляем вниз. Учитываем начальное q, любое d, подстроки ee и ii, включая более длинные серии. Регрессия со штрафом 20 использует стандартизацию на обучении, свободный член и ограничение прогнозов интервалом [0,1]. Для частот по предыдущим строкам страницы той же руки добавляем вес десяти наблюдений с долями (0,15, 0,35, 0,15, 0,10). Следующие строки требуют последовательных номеров. В forecast.tsv gain_percent означает относительное снижение средней квадратичной ошибки. Границы lo и hi относятся к абсолютному снижению при 4999 повторных выборках пергаментов с фиксированными прогнозами. Обучающие выборки перекрываются. nextExcludePair учитывает остальные строки вне пары, nextOthers включает исходную строку в среднее по странице.

**Контроль.** В tests.tsv выполнено 1999 перестановок целых записей внутри страницы одной руки отдельно для первых, внутренних и последних позиций. Метку даёт максимум (число − np)/√(np(1−p)), где p = (число на странице + 0,5)/(записи страницы + 1) для той же руки. Перемешиваем метки на странице у одной руки. В joint.tsv переставляем два чтения вместе по общим строкам. На каждом шаге совпадения между писцами требуем совпадения всех четырёх меток. В lags.tsv среднее произведение отклонений от среднего по странице сравнивается с 1999 перестановками целых строк на странице (0) или по группам из шести номеров (6). В хвостовые вероятности внесена поправка +1. Общей поправки за все поисковые сравнения нет.
