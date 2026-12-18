# What one line predicts about the next

[Русский](../ru/third.md) · [Project](../../README.md) · [Reproduce stages 103–104](../../experiments/lines/README.md) · [Voynich Swarm proposal](../../collaboration/swarm/README.md)

**Third interim report · ASTRA v0.3.0 · 14 December 2026**

We used the composition of one line to estimate the proportion of tokens with each of four features in the following line. On sheets excluded from training, the mean squared error fell by **5.10% in ZL and 5.05% in IT**. Both transcriptions describe the same manuscript. The source text and key remain unknown.

## Evidence and open questions

|Status|Finding|Limit|
|---|---|---|
|Observed in both readings|Lines with a majority of tokens containing ee occurred 40 times against 18.4 expected in ZL, and 50 against 20.9 in IT.|The shuffle preserves page, hand and edge slots. It breaks local vocabulary and repetition.|
|Predictive on other sheets|The first half of a line helps predict its second half. Nearby lines also share composition.|The association weakens when the two middle tokens are omitted.|
|Open hypothesis|A scribe may have maintained a local writing convention over several lines.|Topic, formulaic phrases and imitation can also create clusters. No fixed block length was established.|
|Unsupported in these tests|A four-state counter, standalone aiin or daiin as switches, and a common sequence of line states across hands.|Other state assignments, joined forms or mechanisms remain possible.|

![Percentage decrease in mean squared error for each transcription](../../assets/lines-en.svg)

The first two rows concern halves of the same line. The final two concern successive lines. The fourth row gives the baseline access to all other selected lines of that page and hand outside the pair, including later lines. Each comparison has its own baseline. A percentage change in error is different from the percentage of words recovered.

## The forecast

We measured the share of tokens starting with q, containing d, containing ee and containing ii. A token can contribute to several shares. In ZL at f103r.27 seven of eleven tokens contain ee. IT gives six. This single spelling difference illustrates the need for two readings.

We used 2,302 ZL lines and 2,378 IT lines of at least six tokens. Each fit excluded one of 48 working sheet groups. The baseline uses hand, Currier, line number and length, and earlier same-hand lines on that page. It never uses the target half or target line. For the main next-line test, we compare consecutive numbered lines, 1,860 pairs in ZL and 1,989 in IT. Adding the current line yields the gain above. With other lines on the page also available the gain falls to 3.53% and 3.68%.

Within a line the corresponding gains were 1.91% and 1.83%. Removing one token on each side of the midpoint reduced them to 0.61% and 0.50%. Both approximate 95% intervals for the absolute difference then include zero. Shortening both halves changes the available evidence and the target. In a separate diagnostic excluding lines with any exact token shared across halves, gains were 0.86% and 0.76%.

Adding indicators for standalone aiin and daiin beyond the current line's composition changed error reduction by +0.006% and −0.044%. Permuting intact lines within groups of six consecutive line numbers still left the observed similarity at distances one and two unusually high in both readings. The result at distance three was inconclusive. The extra distance tests were exploratory.

## Why the counter hypothesis weakened

On f80v the first occurrences of four forms follow the apparent countdown daiin → dain → aiin → ain. With every occurrence included in ZL the sequence is daiin, dain, daiin, aiin, daiin, aiin, aiin, ain. The countdown depends on suppressing intervening observations.

Given the next family, a cycle chosen on training sheets predicted 22.7% of within-family choices in each reading. The most frequent training form for the family and hand reached 46.8% and 48.3%. The result also held when comparing all five hands separately, with small samples for hands 4 and 5.

We labelled each line by its largest standardised excess among the four features. The two readings agree on five pairs of seven-line sequences across hands, including f79v.1–7 and f112v.15–21. Joint permutations produced a mean of 3.82 pairs, with an upper-tail probability of 0.3355. This example does not identify a shared code.

[Counter scores](../../results/lines/stats.tsv) · [Forecasts](../../results/lines/forecast.tsv) · [Line shuffles](../../results/lines/tests.tsv) · [Distances](../../results/lines/lags.tsv) · [Joint comparison](../../results/lines/joint.tsv)

## Stage guide

Each entry gives a result and its scope. Linked stage numbers point to selected aggregate tables. The release includes rerun code for the main comparisons in 103–104 and the separate Swarm practice pilot. Earlier entries summarise exploratory work. Their samples and units vary. An EVA letter is a transcription character, and a token is a space-delimited transcription unit. Neither definition settles what the scribes encoded.

|Stage|Observation or limitation|
|---:|---|
|[72](../../results/third/72-counts.tsv)|Joins depend on context. An o before q and k or t after ey or edy stand out. Separation still predominates.|
|73|At 58 selected unspaced sites both readings agree on the context. They agree on the full token in 48. Gap width alone is unreliable.|
|74|Gaps tend to be wider before q than after it. An example on f58r contradicts a strict ban on left joins.|
|75|Across seven contexts q tends to join the following o. A single glyph cannot be inferred from this.|
|76|Random loss of o poorly accounts for continuations after q. Merging qo increased the measured A/B difference.|
|77|Earlier aiin, daiin and ey/edy switches did not reliably improve prediction of qX versus qoX on other leaves.|
|78|The sign immediately after X in q(o)X is informative. Other hands help estimate variant probabilities.|
|79|Both readings suggested the same candidate for inserting o. Selection failed to beat random choice within hand and family. The readings were left intact.|
|[80](../../results/third/80-boundary.tsv)|When variants differ at the first sign, the longer one more often opens a line. The direction for o after q varies between readings.|
|81|At 14 letters, selective deletion of initials yielded seven new matches in ZL and six in IT. Five shared cases do not establish the function of an initial.|
|[82](../../results/third/82-scores.tsv)|Seeing the rest of the first token recovers about 57% of initial letters. Hiding that token reduces accuracy to 22% against a 20–21% baseline.|
|[83](../../results/third/83-benchmark.tsv)|In quire 20 three states predict the next feature set better than two. Ordinary regression performs similarly.|
|84|Some structure transfers to the biological section. Separate rules for qok and qot provided no overall improvement there.|
|85|Preserving adjacent pairs reproduces the apparent inhibition after d. A strict prohibition remains unsupported.|
|86|In quire 13 the d score changes sign between sheets 3 and 4 on both surfaces. Independent clustering places the boundary elsewhere.|
|[87](../../results/third/87-lag.tsv)|At distance three ZL has 773 code matches. The expected count rises from 712 to 752 when shuffling is restricted to the page within a sheet.|
|88|Hand 2 shows a weaker repeat deficit in IT. The readings disagree on dain versus daiin at f84r.23. Deliberate avoidance remains unproven.|
|[89](../../results/third/89-order.tsv)|With adjacent pairs preserved, no hand showed consistent excess on both order metrics.|
|90|Frequencies account for the overlap with candidate grille windows. The positions failed to recover boundaries in the d effect.|
|91|Neighbours aid token recovery from quire 20 to 13. Accuracy remains low and no reversible mapping emerged.|
|92|Binary choices match on f76r.41 and f106r.25. The match disappears when family identities are retained.|
|93|Both readings show three matching groups of five choices. Synchrony disappears beyond the fragment.|
|94|A match spanning 20 choices failed to establish a general period of five on other sheets.|
|95|Removing predictable positions broke the initial match on f75v.39 and f108v.33. No independent stream was recovered.|
|[96](../../results/third/96-ends.tsv)|For mask 9, fixing both ends raised the expected count from 292 to 320 against 359 observed in ZL. This mask was selected after exploration.|
|97|For matched endings, k occurs more often after qo than after o. The test included held-out endings.|
|98|The previous qok or qot choice helps predict the next one on other leaves. The common variant dominates long matches.|
|[99](../../results/third/99-lag.tsv)|Variants repeat more than expected one to three tokens apart within a line. The association weakens across a break.|
|[100](../../results/third/100-test.tsv)|Of four models, copying with an edit best reproduced local order. A reversible substitution of Dante with insertions gave a similar effect.|
|[101](../../results/third/101-directions.tsv)|The ZL Dante demo yielded 398 of 415 inserted tokens with 57 false removals. Similar forward and backward counts in the manuscript weaken the case for frequent one-way insertion.|
|[102](../../results/third/102-hands.tsv)|All four combinations of q and e/ee occur consecutively at f84v.8. No other page in the sample has a contiguous complete four-form set under the tested rules.|
|[103](../../results/lines/stats.tsv)|The fitted four-state cycle lost to the within-family frequency baseline in all five hands. Hands 4 and 5 have few observations.|
|[104](../../results/lines/forecast.tsv)|Line composition improved prediction of the next line in both readings. Standalone aiin and daiin added no reliable gain beyond composition.|
