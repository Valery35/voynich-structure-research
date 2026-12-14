# ASTRA Memory v2 · Память исследования

[English report](../research/en/memory.md) · [Русский отчёт](../research/ru/memory.md)

Download [external.html](external.html) or [index.html](index.html) via **Download raw file** and open locally. Both contain the Russian reports, interactive maps and search. Select X04 for the new boundary experiment. The X cards distinguish source claims from ASTRA’s proposed tests. See [the catalog](catalog.md) for a plain-text alternative.

На GitHub скачайте один из HTML-файлов кнопкой **Download raw file** и откройте локально. Обе карты работают без сервера. Для просмотра в GitHub используйте [каталог](catalog.md). Старые отчёты сохранены как рабочие снимки. Упомянутые в них локальные файлы и команды относятся к исходным экспериментам и могут отсутствовать в этом выпуске.

![ASTRA Memory v2](external.png)

Версия 2 · [Карта внешних гипотез](external.html) и [пилот X04](external.md). 20 внешних тезисов и 30 перекрёстных вопросов. Для пересчёта пилота запустите `python juncture.py /path/to/ivtff` из этой папки. Входы те же, что для B01. Сборка графа читает data/models.txt и data/rivals.txt.

Начните с **[интерактивной карты](index.html)** или [выводов](report.md). Карта содержит весь текст 134 описанных этапов с выделенными разделами объединённого отчёта, план 132, 20 гипотез, 19 внешних источников и семь тематических связей. Открывается в браузере без сервера. Для внешних ссылок нужен интернет.

## Навигация

- Наберите 104, H11, B01, Q13, aiin или фамилию автора. Галочка расширяет поиск на исходные отчёты. Номер означает номер этапа. ID с буквой указывает тип карточки.
- Нажмите «7 связей», чтобы начать с синтеза. «Окружение» показывает прямые связи выбранной карточки. «ASTRA» возвращает обзор. Текст отчёта раскрывается в карточке этапа.
- [Текстовый каталог](catalog.md) содержит все краткие записи. В reports лежат текстовые снимки локальных отчётов на момент сборки. Старые относительные ссылки в их содержимом относятся к исходным каталогам опытов. Большие таблицы и сканы туда не копировались. Для разделов 125–127 полный исходный файл — reports/joint125.txt. Вместо рабочих указаний по 132 приведено резюме плана.
- [Публичный проект](https://github.com/Valery35/voynich-structure-research) · [данные и авторство источников](https://github.com/Valery35/voynich-structure-research/blob/main/data/README.md).

## Поиск и форматы

Это самостоятельная исследовательская база. Формат базы Munin не менялся, автоматическое подключение MCP не выполнялось. SQLite с FTS5 можно опрашивать через Python 3.10+ без внешних модулей.

```sh
python recall.py H11
python recall.py H08 --rel против
python recall.py 135
python recall.py 'aiin AND daiin' --limit 5
```

В astra.sqlite таблица nodes хранит ID, тип, краткий результат, статус, следующий тест, путь, хеш снимка и путь исходного файла относительно каталога voynich. Таблица edges хранит a, b, rel, note. Направление S → H означает отношение результата к гипотезе. W → H или S связывает стороннюю работу с темой. B → H, S или W собирает карточки синтеза. H → H задаёт смысловое сопоставление, а не причинную стрелку. search — полнотекстовый индекс. Русская морфология не нормализована, используйте префиксы вроде строк*.

[GraphML](data/astra.graphml) предназначен для Gephi, Cytoscape и других графовых инструментов. [JSON](data/graph.json), [карточки TSV](data/nodes.tsv) и [связи TSV](data/edges.tsv) содержат те же метаданные. [Пересечения](data/coverage.tsv) показывают совместную разметку этапов и сторонних работ по 35 парам гипотез. Тексты первоисточников входят в SQLite и автономный HTML. Публикация внешних работ в архиве ограничена ссылками и пересказом.

## Пересборка и проверка

Исходники разметки находятся в data/*.txt. Знаки +, -, ~ и ? означают поддержку, результат против проверенной версии, уточнение и тематическую связь. Краткие выводы 1–44 взяты из русскоязычного указателя проекта. Последующие карточки размечены по локальным отчётам. Числа графа в шапке относятся к данному снимку.

```sh
python build.py
python coverage.py
python recall.py B01
```

По умолчанию при наличии соседних папок voynich и voynich-structure-research программа обновляет снимки из них. В отдельной распакованной папке берёт сохранённые снимки. Для необязательного теста интерфейса test_ui.py использованы Playwright и системный Chromium.

Новый опыт B01 воспроизводится из папки с исходными [ZL3b-n.txt](https://www.voynich.nu/data/ZL3b-n.txt) и [IT2a-n.txt](https://www.voynich.nu/data/IT2a-n.txt). При пересчёте сверяйте контрольные суммы с data/inputs.sha256 до запуска. Использована NumPy 2.3.5. Входные транскрипции в архиве отсутствуют.

```sh
python bridge.py /path/to/ivtff
```

Таблица data/bridge.tsv содержит полные выборки pool, 1A, 2B, 3B и пересечение адресов same и same2B. Q13 и other2B относятся к полным выборкам 2B. drop1–drop5 исключают по одному бифолию Q13 из всей 2B. В supplements — дополнительные отчёты 128, декабрьский пилот по стыкам и скрипт с результатами контроля размера обучения. Для pilot.py рабочая папка должна находиться непосредственно внутри каталога с транскрипциями. Лицензия и уведомление в supplements относятся к материалам из публичного проекта ASTRA.

## Reproduction from a checkout

Use Python 3.10+ and NumPy 2.3.5 for the numerical tests. Supply the two IVTFF files from [the data guide](../data/README.md) in one directory. Both scripts check [the input hashes](data/inputs.sha256). The map builds from the included report snapshots. SQLite needs FTS5. For the optional UI smoke test, install Playwright and Chromium at /usr/bin/chromium.

```sh
cd memory
python juncture.py /path/to/ivtff
python bridge.py /path/to/ivtff
python build.py
python coverage.py
python recall.py X04
```

In [juncture.tsv](data/juncture.tsv), use join, all, 100 and pool for the main X04 comparison. In [null.tsv](data/null.tsv), length 1 preserves length. In [bridge.tsv](data/bridge.tsv), same and same2B are the matched B01 samples. Source notes link out to third-party works. The [project notice](../NOTICE.md) applies.
