# ASTRA-340 · Three stars and a recurring form

On f112v, all three paragraph openings beginning with pcho contain the separate token olkeedy. No other annotated opening on this page contains it. ZL and IT agree on these three cases, although their paragraph boundaries differ elsewhere. The stars are visible in the scans.

| Location | Opening | Position of olkeedy | Position of okeedy |
|---|---|---:|---:|
| [f112v.15](15.jpg) | pchodain | 4 | 2 |
| [f112v.20](112v20.jpg) | pchoraiin | 4 | absent |
| [f112v.27](27.jpg) | pchodain | 9 | 5 |

On [f112r.27](112r27.jpg), pcholkeedy admits a graphical split into pch and olkeedy. All three occurrences of pchodain open paragraphs, but [f115v.18](115v18.jpg) lacks the expected continuation. The pattern on f112 could also result from copying. No lexical meaning has been recovered.

## Positional readings

| Observation | ZL | IT |
|---|---:|---:|
| Line-initial pcho… opens a paragraph | 35/37 | 39/40 |
| Other line-initial p… opens a paragraph | 262/300 | 298/338 |
| Line-initial daiin continues a paragraph | 155/156 | 150/153 |
| Standalone aiin begins a line | 0/285 | 0/425 |
| Other a-initial forms begin a line | 8/883 | 9/1237 |
| Tokens ending in am end a line | 426/582 | 497/678 |
| Tokens ending in am end a paragraph | 43/582 | 52/678 |

Excluding bifolia T5, M2 and M3 gives 29/31 and 33/34 for pcho openings, 135/136 and 129/132 for daiin continuations and 380/531 and 446/618 for am at line ends. This sensitivity check uses previously examined material. The two transcriptions describe one manuscript. The position effects have precedents in [Currier](https://www.voynich.nu/extra/curr_main.html). The meaning of l remains unresolved.

## Transfer test

For each opening with the selected prefix, we searched other openings with the same prefix on the same leaf for the remaining string as a complete noninitial token of at least three letters. We shuffled opening-line tails within leaves 4,999 times. For pch we found 3 and 6 directed pairs against means of 2.00 and 3.31. Excluding T5 left 0 and 3 against means of 1.33 and 2.65. The local pattern does not establish a general abbreviation rule. Twelve prefixes were explored after inspection.

Run python check.py, python echo.py and python leaf.py with pandas and numpy. Input tokens.tsv comes from ZL3b-n and IT2a-n via extract.py. We kept lowercase ASCII tokens delimited by periods in P lines and preserved original positions when excluding ambiguous groups. Paragraph markers come from the transcriptions. See [summary](summary.tsv), [controls](controls.tsv), [leaf cases](leaf_cases.tsv) and [Yale scans](https://collections.library.yale.edu/catalog/2002046).
