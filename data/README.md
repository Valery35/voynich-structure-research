# Sources and reproduction · Источники и пересчёт

| Source · Источник | Role · Роль |
|---|---|
| [Yale, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046) | Facsimile and folio references · Сканы и номера листов |
| [IVTFF catalogue and credits](https://www.voynich.nu/transcr.html) | Zandbergen–Landini [ZL 3b](https://www.voynich.nu/data/ZL3b-n.txt) and Takeshi Takahashi [IT 2a](https://www.voynich.nu/data/IT2a-n.txt) |
| [Hands and writing](https://www.voynich.nu/writing.html#davis) · [Folio catalogue](https://www.voynich.nu/folios.html) | Lisa Fagin Davis’s hand assignments and codicology · Почерки и строение рукописи |
| [Currier, 1976](https://www.voynich.nu/extra/curr_main.html) | Earlier observations on line position and token boundaries · Ранние наблюдения о строках и стыках |
| [Caesar, De bello Gallico](https://www.thelatinlibrary.com/caesar/gall1.shtml) | Latin prose, books I–VII in sequence · Латинская проза, книги I–VII по порядку |
| [Nicholas Culpeper, The Complete Herbal](https://www.gutenberg.org/ebooks/49513) | English herbal, starting with the description of adder’s tongue · Английский травник с описания ужовника |

## English

The two transcriptions are readings of a single manuscript. They are sensitivity checks, not independent samples. We retain consecutively numbered complete paragraphs marked P, choose the first alternative, separate uncertain spaces except in the join variant, and break at interrupted or unreadable positions. On f115r, paragraphs starting after line 12 are assigned to hand 3 and earlier ones to hand 2. A bifolio is a folded sheet forming two leaves. The scripts group by quire and bifolio number. The assigned hands, section labels and order of folios are working assumptions.

Selected studies include attributed scan details, page images and transcription excerpts. Full transcriptions and control books are external inputs. Check the source terms before reuse. The downloader retrieves both IVTFF files over HTTPS on the first run. Stage 44 also fetches the seven Latin HTML pages and the [English text](https://www.gutenberg.org/cache/epub/49513/pg49513.txt). It retains the first 34,090 lowercase alphabetic words of each normalised control. Files are cached under this directory. The scripts check [SHA-256 digests](../scripts/hashes.json) of the transcriptions, derived tables and normalised controls. If upstream files change, supply the matching version locally. Never silently substitute a different reading.

## Русский

Обе транскрипции описывают один памятник. Их сравнение проверяет чувствительность к разметке. Берём полные абзацы P с последовательной нумерацией строк и первый из альтернативных вариантов знака. Сомнительный пробел разделяет записи, кроме варианта join. Пропуски и разрывы разделяют фрагменты. На f115r абзацы с началом после строки 12 отнесены к писцу 3, более ранние — к писцу 2. Бифолий — сложенный вдвое лист пергамента, образующий два листа книги. Группировка использует номер тетради и бифолия. Атрибуции писцов и разделов и порядок листов приняты как рабочие допущения.

Оригинальные изображения, полные транскрипции и книги в Git не включены. Условия использования указаны у источников. При первом запуске программа получает два файла IVTFF по HTTPS. Для этапа 44 дополнительно загружаются семь страниц латинского текста и [английский текст](https://www.gutenberg.org/cache/epub/49513/pg49513.txt). Сохраняются первые 34 090 слов каждого контрольного текста в нижнем регистре после нормализации. Исходные файлы остаются в этом каталоге. Проверяются [контрольные суммы](../scripts/hashes.json) транскрипций, подготовленных таблиц и контрольных отрывков. При изменении внешних данных нужна соответствующая версия файла.

## Commands · Команды

Linux, Python 3.12, curl, g++ (C++17 with libstdc++ for 43 and 44). Run at repository root · Запуск из корня репозитория.

```bash
python scripts/check.py
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/run.py 42
python scripts/run.py 31 41 43 44
(cd work/44 && python ../../experiments/44/decode.py)
```

The offline check needs only the Python standard library. The complete run can take several minutes. Programs write to `work/<stage>` and compare the selected outputs against the published TSV files. Exact matches may depend on library and compiler versions. Stage 44 decodes the constructed example only. [Result guide](../results/README.md).

Для автономной проверки достаточно стандартной библиотеки Python. Полный расчёт может занять несколько минут. Программы записывают данные в `work/<этап>` и сверяют выбранные таблицы с опубликованными TSV. Точное совпадение может зависеть от версий библиотек и компилятора. На этапе 44 декодируется только искусственный пример. [Описание результатов](../results/README.md).

## v0.3.0

[Rebuild stages 103–104 and document exclusions](../experiments/lines/README.md) · [Повторить сравнение Swarm](../collaboration/swarm/README.ru.md) · [Practice split and inputs](../collaboration/swarm/pilot/README.md)

These two analyses use different selections of the same source files. The line study inherits the stage 95 sample. The practice pilot constructs its own IVTFF selection and uses public practice IDs. No private evaluation pages were requested.

Два анализа используют разные выборки из одних исходных файлов. Исследование строк наследует отбор этапа 95. Пилот заново выбирает строки IVTFF и использует идентификаторы открытого тренировочного разбиения. Скрытые проверочные страницы не запрашивались.
