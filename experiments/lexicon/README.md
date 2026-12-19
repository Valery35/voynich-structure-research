# ASTRA · Словарь и язык / Dictionary and language

[Словарь](https://astra-voynich.burblingblock8.chatgpt.site/lexicon.ru) · [Dictionary](https://astra-voynich.burblingblock8.chatgpt.site/lexicon) · [Адреса / Loci](../../docs/attestations.tsv) · [Группы / Strata](../../docs/strata.tsv) · [f58](../../docs/bridge.tsv)

## Русский

Объем проверки — 5 214 адресов IVTFF, общих для ZL 3b и IT 2a и совпадающих по типу P, L, C или R. Проверены 136 выбранных форм и сочетаний из словарных статей и контрольных примеров. У 132 есть хотя бы один пример хотя бы в одной транскрипции. Четыре остальных включают начала слов, которые при таком поиске не учитываются в составе длинных форм. Это выборочный словарь.

Из разметки ZL взяты рука с поправкой на смену в строке, Currier, тип иллюстрации и тетрадь. Отдельно указана тема по классу иллюстрации, для M и N по тетради. Поэтому f76r относится к купальням с типом страницы T. Для подсчета берется вся строка или подпись один раз, повторы внутри нее не увеличивают вес. Явные границы — точки и разрывы у рисунков. Неоднозначные формы с запятыми, скобками и специальными знаками не принимаются за точные слова. Совпадение по адресу не гарантирует совпадения позиции в строке.

В match знак = означает одинаковую форму по одному адресу, Z и I — только одно чтение. В знаменателе все три группы. Устойчивое чтение требует пяти совпадений, доли от 80% и двух двойных листов. Повторное — два и более случая ниже этого порога. Единичное — один. Пороги редакционные. Они описывают согласие двух чтений. Достоверность перевода по ним вычислить нельзя.

Среди строк одного писца в одной теме сравнение A и B возможно только для третьей руки в записях со звездами. Все 80 строк A относятся к f58. Таблица bridge.tsv включает все 372 формы, согласованно прочитанные на f58, вне зависимости от отбора в словарь. Для 20 форм числа положительны во всех восьми столбцах. Частотные слова проходят такой отбор легче. Это список для дальнейшей проверки, а не указание на родство языков.

## English

We aligned 5,214 loci with matching IVTFF addresses and matching P, L, C or R classes in ZL 3b and IT 2a. Of 136 selected exact queries, 132 have an instance in at least one reading. Prefixes alone do not count within longer words. The index is selective.

ZL supplies hand including inline changes, Currier class, illustration class and quire. Subject follows illustration class except for M and N, which follow the quire. Thus f76r belongs to bathing and has page type T. Each line or label counts once regardless of repetition. Full stops and illustration gaps delimit words. Tokens with commas, brackets or special signs cannot match plain forms. Locus agreement does not guarantee positional agreement.

In match, = indicates agreement and Z or I indicates presence in only one reading. All three groups form the denominator. Consistent requires at least five agreements, at least 80% agreement and at least two bifolia. Repeated requires at least two agreements below this threshold. Single means one. The thresholds are editorial and cannot measure translation accuracy.

Only starred entries in Hand 3 contain both A and B in a single hand and subject. All 80 A lines are on f58. The bridge table includes all 372 agreed forms on f58 regardless of glossary selection. Twenty occur in all eight columns. This favors frequent words and cannot establish language identity.

## Reproduction / Воспроизведение

Python 3, beautifulsoup4. [Transcriptions](https://www.voynich.nu/transcr.html) · [SHA-256](../571-572/phase571/hashes.txt). From repository root, with both files in INPUT.

```sh
python experiments/lexicon/count.py INPUT
python scripts/glossary.py
python scripts/edition.py
python scripts/check_sections.py
```
