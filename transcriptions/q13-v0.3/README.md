# ASTRA · Beinecke MS 408 · Quire XIII · 0.3 candidate

**For independent review.** This is a diplomatic reading proposal based on ZL 3b, with comparisons against IT 2a and Yale photographs. It is not a new alphabet or a fully independent manual transcription. EVA strings in the candidate are editorial readings. The unconstrained image recognizer output is separate. No translation is proposed.

[Online viewer](https://astra-voynich.burblingblock8.chatgpt.site/q13-reader.html#f75r.9) · [Русский](README.ru.md) · [Transcription](ASTRA-Q13-0.3.txt)

## Quick review

Open the online viewer and click English. The first example is f75r.9. For a fresh review enable Hide readings, select New 772, click a word to enlarge it, and type your own reading before revealing the alternatives. Set the filter to All loci for an address outside the current selection. Save notes as JSON before closing the tab. Nothing is sent. The focus is the short hook in f75r.9, the descending q in f76r.54 and the separately recorded superscript in f81v.13. Caps.html is a smaller static illustrated set of 27 disagreements and 4 controls. The language switch covers navigation and instructions. Some individual editorial comments are in Russian.

The 0.3 reading changes checkhy to sheckhy at f75r.9 only. The short mark appears detached from the preceding line. This is a proposal even though the image model also suggests sh. There are five proposals carried over from 0.2 (f76v.19, f77r.12, f79r.40, f82v.10, f83v.1). At f82v.10 the space is less certain than the upper stroke. The source EVA encoding, original locus numbers and control tags are preserved. No new EVA symbols were introduced. The visual notes belong in a separate layer.

## Coverage and limits

20 Yale scans, 917 loci. 125 L entries retain the earlier visual review. 792 P entries have word-based regions and machine readings, including all 772 not covered by the earlier focused check. No second human reading is claimed. 6,776 rectangles follow the Voynichese (VE) division into words. They are anchors, not assertions about authentic spacing. The display buttons are VE readings. The ASTRA fragment under the magnifier is projected onto those boxes and can be offset, especially for repeated or fused words. The full ASTRA line is authoritative for this release. For f76v.27 an empty box for the extra chckhey in IT/VE was discarded. Four ambiguous positions (f76r.1, f79v.22, f83r.32, f84r.45) include question marks in IT with no corresponding independent VE letter. The lining of these regions is less certain. Approximate crops can clip ascenders and descenders, or include adjacent lines. Consult the scan before making a change.

The OCR is independent of the Q13 *reading* at inference, not of its segmentation. Training used 9,707 VE-labelled word images from 21 other sides (104r–116r excluding missing leaves 109–110). The first two sides, 103r and 103v, were held out. No Q13 targets were used for training or decoding. The model uses a small CNN with CTC and greedy decoding averaged over five input shifts. No language model. Validation against VE gave 535/974 exact words, 596 single-character edits in 4,999 reference letters (11.92%). On the 772 target loci 3,928/6,600 VE words matched exactly. These results rule out automatic replacement of the editorial text. Errors include omitted initials, tall characters, ink from other lines and similar loops.

On the focus 772, the first-option ASTRA projection has 33,100 comparison positions. Raw image OCR has 33,029 characters. Unit-cost edit alignment gives 30,343 matches, 2,423 substitutions, 334 omissions and 263 insertions. Only 31 complete projected lines match. This compares two readings, not an accuracy estimate or proof of manual verification. The projection discards spaces, tags, punctuation and numeric escapes and takes the first alternative in brackets. It keeps question marks. The full diplomatic file preserves source notation. Letter positions describe EVA characters, not necessarily distinct glyphs.

A separate conditional test compares the best CTC paths of the VE word and the same word with one ch/sh pair flipped. It uses the VE reading, and must not be presented as blind OCR. 2,563 candidate pairs in P, including 2,486 on the 772 target lines, were screened on contact sheets. The 27 model/VE disagreements were also inspected in context. The screen does not cover every isolated pen mark or every possible abbreviation. Score signs are not calibrated probabilities. Differences in ink shape are not automatically different letters.

## Files

- ASTRA-Q13-0.3.txt — complete Q13 IVTFF-style extract. The reference baseline and patch are in data. UTF-8 TSV files have headers. Read as text.
- data/lines.tsv — parallel readings, preserving raw inline notation. OCR_spaced uses VE word boundaries, with ? for an empty prediction. Review labels OCR and OCR+targeted do not mean human verification. See caps.tsv for more focused observations.
- data/words.tsv — VE word index within page (zero based), raw model prediction, VE reference, and local normalized cross-correlation (NCC) for registration. NCC measures image similarity, not reading quality.
- data/characters.tsv — edit alignment. offset0_ASTRA refers to the raw ASTRA field, including tags, zero based. x_est and OCR_x_est are estimated horizontal positions, not exact outlines. VE_index0 joins to words.tsv using the page. Extra OCR letters have no ASTRA offset.
- data/caps.tsv — zero-based mark ID, VE group offset, suggested crop, log score difference (positive favours sh), review notes. Coordinates here and in the other 0.3 tables are pixels in the original Yale JPEG, upper-left origin, x1/y1 exclusive. Prior 0.2 decisions use xywh.
- data/sources.tsv and data/inputs.tsv — public URLs and SHA-256. data/raw_validation.txt has page, VE box count (including non-body entries), exact words, edits and reference letters. Training log columns after the data header are zero-based epoch, seconds, last batch loss, validation word agreement, sample predictions.
- src — scripts and model weights. See REPRODUCE.md. No third-party data or software is relicensed by this package.

Sources: [Yale Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046), [Voynichese](https://www.voynichese.com/), [ZL 3b](https://www.voynich.nu/data/ZL3b-n.txt), [IT 2a](https://www.voynich.nu/data/IT2a-n.txt). Cite the underlying sources alongside the working edition. VE and IT are closely related and do not count as two independent votes.

## По-русски

Рабочая редакция ASTRA 0.3 на основе ZL. Уточнено чтение одного места f75r.9. Система обозначений EVA сохранена. Все 772 оставшиеся записи прошли машинную посимвольную сверку, дополненную визуальным просмотром надстрочных элементов. Полной независимой ручной вычитки 772 строк нет. Привязка теперь опирается на прямоугольники слов. Границы слов зависят от Voynichese. Рамки и центры букв приблизительные. Для повторной вычитки включите «Скрыть чтения», выберите «Новые 772» и запишите свой вариант. Перед закрытием вкладки скачайте заметки. В Caps.html находятся спорные места и контрольные примеры. Заголовки таблиц и координаты описаны выше.
