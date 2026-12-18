# 2 · Shared boundaries and different spelling preferences

[Русский](../ru/02-variation.md) · [Project](../../README.md)

[Prescott Currier’s 1976 paper](https://www.voynich.nu/extra/curr_main.html) already described line position and restrictions between the end of one token and the start of the next. In particular he reported frequent final y before initial qo in Biological B. Our narrower question is how much of this pattern generalises. Priority for the quantitative refinements has not been established.

## Transfer across A and B

We selected whole passages so that the training samples contained roughly equal numbers of characters. For each group we tested all models on the same positions.

| Train → test | Next character correct | Boundary F1 |
|---|---:|---:|
| A → A | 48.3% | 0.866 |
| B → A | 41.2% | 0.851 |
| B → B | 52.5% | 0.899 |
| A → B | 43.2% | 0.860 |

In the earlier herbal sample the first occurrence of ed/eod or hd/hod within a token contained the optional o in 420/463 cases in A and 148/997 in B. Removing tokens containing dy or daiin left 154/176 against 35/172. The later complete-paragraph filter drops 13 A cases on f11v and f49v, leaving 408/450. Hand 1 dominates herbal A and different hands wrote B. Currier groups themselves reflect textual features. Neither the contrast nor the transferable boundaries establish a common source language.

## Which side predicts d?

Take two locations with the same page, paragraph-opening status, position band and base string X. Exactly one contains dX. A model trained on hands 1 and 2 outside quire 20 ranks these locations in hands 3 and 5. Ties count half. Each pair gets weight 1 divided by the number of sites in its matched group. Of 374 eligible sites in 111 groups, 354 belong to hand 3.

- Last EVA character on the left — **88.8%** correct weighted pair choices.
- First character on the right — **55.3%**.
- Left, excluding aiin throughout — **88.6%**.

For instance, on f105r the third tokens of paragraph-corpus lines 16 and 18 occur in `oteeeos aiin odal` and `oleedy daiin al`. This is a restricted two-choice task. It does not identify d as a prefix. Across the paragraph corpus only 3,196 of 11,573 occurrences of d start tokens, compared with 5,168 of 5,201 occurrences of q.

## Other physical dependencies

In quires 13 and 20, a single parameter learned from the other leaf improved spelling predictions on 10/11 bifolios. The mean gain was only 0.00757 bits per observation and fell to 0.00077 when the family involving i counts was removed. This observation merits replication. It does not determine the sequence in which the sheets were written.

[16 · Variants](../../results/16/broad.tsv) · [23 · Paired leaves](../../results/23/results.tsv) · [31 · Transfer](../../results/31/transfer.tsv) · [41 · Pair choices](../../results/41/boundary.tsv) · [42 · Letter positions](../../results/42/letters.tsv)
