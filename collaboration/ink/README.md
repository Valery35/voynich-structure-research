# How far have we got with the Voynich manuscript?

[Compare the signs](https://astra-voynich.burblingblock8.chatgpt.site/progress.html#ink) · [Русский](README.ru.md)

The main text remains unread. We can identify recurring patterns in paragraph openings and measure differences between signs that share one transcription.

## What we can read from the structure

[Paragraphs.](https://astra-voynich.burblingblock8.chatgpt.site/report.html#pavia) In two transcriptions we checked 757 and 529 paragraph openings. No opening sequence of three forms occurred again at the start of another paragraph in those samples. Internal sequences did repeat. Position matters, but the observation supplies no word meanings.

[Quire XIII.](https://astra-voynich.burblingblock8.chatgpt.site/q13.html) Edition 0.3 covers 917 entries on 20 pages, including 125 labels and isolated signs. At [f75r.9](https://astra-voynich.burblingblock8.chatgpt.site/q13-reader.html#f75r.9), a small hook prompted the proposed reading `sheckhy` alongside `checkhy`. Independent manual review of 772 OCR comparisons is still pending.

[Three-way check.](https://astra-voynich.burblingblock8.chatgpt.site/rings.html#comparison) On 51 partially masked cards, ASTRA, Alex Bouchard and BTTP located star centres within 10 pixels on 39 of 46 eligible cards and hands on 4 of 31. The proposed reach effect near `oky` remains unconfirmed.

## When the same transcription hides a difference

In [BTTP’s examples](https://x.com/BTTP1605/status/2136748862509388051), the upper right loop of EVA `k` changes within repeated `okaiin`. The first sign had both a darker loop and a higher left tip in only one of nine comparison pairs using our fixed central disk. A second pair qualified when we measured the lightest area, with less than one pixel of height difference.

Across 214 additional signs on 34 panels assigned to five hands, smaller loops tended to look darker. Within-panel rank correlations were −0.48 for radius, +0.03 for stem tilt and −0.02 for width. Radius and darkness share a measurement boundary. The sample cannot establish a personal habit or a second letter.

## f40r.9 · One pale upright

![Yale University Library · Beinecke MS 408 · f40r.9](../../docs/ink/40r.png)

| Position | Left contrast | Right contrast | Loop centre RGB |
| --- | --- | --- | --- |
| 1 | 27.7 | 26.8 | 215 · 198 · 189 |
| 2 | 17.9 | 48.4 | 120 · 98 · 82 |
| 3 | 40.5 | 42.6 | 128 · 109 · 92 |

The middle `k` on [f40r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006152) has a pale left upright. Its crossbar, right upright and loop are dark. The two upright contrasts differ by 30.5 L* units. Among 20 nearby signs the median absolute difference was 3.15 and the maximum 14.51. Contrast is the local parchment lightness minus stroke lightness.

We found no separate parallel trace in 40 cross sections of the lower uprights. A second pass over part of the sign is possible. Separate strokes during initial writing could also produce this contrast.

## f113v.22 · Two dark loops

![Yale University Library · Beinecke MS 408 · f113v.22](../../docs/ink/113v.png)

| Position | Left contrast | Right contrast | Loop centre RGB |
| --- | --- | --- | --- |
| 1 | 41.5 | 43.6 | 115 · 89 · 77 |
| 2 | 41.8 | 42.6 | 202 · 185 · 170 |
| 3 | 41.6 | 38.8 | 208 · 194 · 182 |
| 4 | 40.5 | 45.9 | 123 · 100 · 80 |
| 5 | 36.9 | 39.1 | 200 · 186 · 175 |

On [f113v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006271) the first and fourth loops are dark. Relative to upright pixels of similar lightness, their centres shift by −2.08 and −0.88 on the yellow–blue axis b*. The first centre looks less yellow in all 36 comparisons with nearby marks across two formats, two smoothing scales and nine centre positions. The fourth changes direction. All comparisons use the same scan.

The RGB columns give channel medians in a four-pixel-radius disk. In CIELAB we matched each centre pixel to at least three upright pixels within 1.5 L* units. Surface texture, ink density and imaging can affect hue. The scan cannot establish a different ink composition.

## What a second pass could hide

![Model only. Columns show one pass, exact retracing, partial retracing, inward spiral and pooling. R is the path radius in pixels.](../../docs/ink/simulation.png)

We simulated 720 combinations of path, radius, nib angle and shape. Retracing a wide loop along the same contour left its centre pale. In a separate test the detector missed all parallel passes displaced by 1–4 pixels. At 8 pixels it detected 28 of 36. These figures describe a mathematical model. We have yet to test a physical pen.

## What would change the reading?

Keep EVA intact and record loop shape separately. First, film a pen writing single strokes, wet and dry retracing and deliberate fills. Then check which differences survive at manuscript resolution. Finally, test whether the same distinction predicts how a sign is used on previously unseen folios, controlling for hand and size.

The language, word meanings and medical purpose remain open questions. A reading would need to work on new passages and allow other researchers to reproduce it.

## Evidence and replication

[44 signs · CSV](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/ink/all.csv) · [Images and Python](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/ink/measurements.zip) · [Five hands · CSV](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/ink/loops.csv) · [Offline atlas · 282 windows](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/ink/loops.zip) · [GitHub](https://github.com/Valery35/voynich-structure-research/blob/main/collaboration/ink/README.md)

The 44 signs include eight targets and 36 neighbours. The atlas contains 282 windows, including 25 unscored. Run `bash run.sh` inside each extracted archive with Python, NumPy, pandas, SciPy, Pillow and OpenCV. The hand assignments follow the H field in [ZL3b](https://www.voynich.nu/data/ZL3b-n.txt).
