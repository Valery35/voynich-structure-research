# ASTRA · 148 записей / 148 entries

[Справочник](https://astra-voynich.burblingblock8.chatgpt.site/entries.ru) · [Index](https://astra-voynich.burblingblock8.chatgpt.site/entries) · [Методы](phase571/report.md) · [Проверки](phase572/report.md) · [English results](../../research/en/astra-1.md#results)

В 129 записях совпали границы без дополнительной звезды внутри. Для независимого от перестановочного шума расчета stability.py оставляет оба конца строки на месте. Для n внутренних слов из двух непересекающихся групп с частотами a и b ожидается ab/n соседств внутри. К этому добавляется b/n для первого слова из первой группы и a/n для последнего из второй. Проверены строки длиной от четырех слов. T за пределами всех 148 карточек, M — второй писец в купальнях.

Both boundaries agree without internal stars for 129 entries. For an exact expectation stability.py holds both endpoints fixed. Given n interior words with counts a and b from disjoint groups, the expected interior count is ab/n. Add b/n if the first word belongs to group one and a/n if the last belongs to group two. Lines have at least four words. T excludes the 148 cards. M covers Hand 2 bathing texts.

Python 3, numpy, pandas, scikit-learn. Place [ZL3b-n.txt and IT2a-n.txt](https://www.voynich.nu/transcr.html) here in a working copy. From this directory run

```sh
cd phase571
sha256sum -c hashes.txt
python test.py
python extra.py
python pairs.py > pairs.log
cd ../phase572
for script in make check joint position transfer ends stability
do
  python "$script.py"
done
```

[Exact means](phase572/stability.tsv) · [Labels](phase572/links.tsv) · [Entries](phase572/catalog.tsv) · [Pairs](phase572/pairs.tsv) · [Negative control](phase572/joint.tsv)
