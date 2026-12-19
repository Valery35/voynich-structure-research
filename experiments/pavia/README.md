# Pavia and the Voynich manuscript · Павия и рукопись Войнича

[English](../../research/en/pavia.md) · [Русский](../../research/ru/pavia.md) · [IVTFF](https://www.voynich.nu/transcr.html)

Run with Python 3.9+ from this directory. Запуск из этого каталога с Python 3.9 или новее.

    python check.py /path/to/folder/with/transcriptions > control.txt

Use IT2a-n.txt and ZL3b-n.txt. Compare SHA-256 with the committed [control.txt](control.txt). The script regenerates [counts.tsv](counts.tsv) and [hits.tsv](hits.tsv). Only P loci starting a block at an explicit <%> marker or continuing it on the page are used. A new start, end marker or page ends the block. Each line is tokenized separately and words are concatenated within blocks. A drawing interruption marked <-> separates tokens. Other angle-bracket annotations are removed. A token outside a–z blocks a match. Commas remain unresolved (0) or split tokens (1). When skipping one token this skips a whole unresolved token too.

The search tests each eligible opening against every window in a different block, including on the same page. Skip 0 or 1 token, compare n tokens in order with up to max_diff substitutions, no gaps. The two alternating subsequences index all windows with at most one mismatch. A source contributes once to matched_starts even with several hits. Target addresses identify paragraph starts, positions count from 1. The control selects one qualifying internal triple independently and uniformly in each eligible paragraph with such a window. With p the fraction of these windows recurring internally elsewhere, expected hits are the sum of p, and the probability of zero is the product of (1−p). This descriptive reference does not control vocabulary or line position. Multiple settings and shared source material preclude treating the two readings as independent replications.

Положите IT2a-n.txt и ZL3b-n.txt в указанный каталог и сверьте SHA-256 с сохраненным control.txt. В строках типа P берем абзацы с явным началом <%> до конца абзаца, нового начала или конца страницы. Строки разбираем по отдельности, затем соединяем списки слов. Знак <-> разделяет слова. Прочие пометы в угловых скобках удаляем. Токены вне a–z исключают окно. Запятые оставляем нерешенными (0) или делим по ним слова (1). При skip=1 пропускаем первый токен целиком, даже если его границы спорны.

Сравниваем n слов с каждым фрагментом другого абзаца, включая ту же страницу. Разрешено max_diff замен без сдвига. В counts.tsv считаем каждое совпавшее начало один раз. В hits.tsv адрес цели указывает начало абзаца, позиция отсчитывается от единицы. В контроле из каждого пригодного абзаца с внутренней тройкой независимо выбираем одну такую тройку равновероятно. Если p — доля внутренних троек абзаца, встречающихся внутри других абзацев, сумма p дает ожидаемое число совпадений, произведение (1−p) — вероятность нуля. Это ориентир без поправки на лексику и позицию в строке. Проверено несколько вариантов на одних и тех же страницах.
