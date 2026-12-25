# Reproduction

Python 3, Pillow 13.0.0, requests 2.34.2 and DejaVu Sans. Run here.

```
sha256sum -c lock.txt
python fetch.py > received.txt
diff hashes.txt received.txt
python prepare.py
python cards.py
python measure.py
```

The first and last command suffice with the four Yale JPEGs present and the checked-in transform and order. The hash list is a local integrity check, no public timestamp. The key is included here. For another assessor distribute blind-kit.zip only. The assessor in this pilot knew the prior interpretation. The shuffled cards and partial text masks reduce exposure without ensuring blindness.

- points and audit are manual estimates by a single AI assessor. Each row gives card, quality, shoulder, hand, radiate centre, then optional tentative segment vertices. Coordinates start top left, x right and y down. First pass uses the 200 px panels below numbers, second uses open.py crop offsets. CSV files report original Yale pixels. mapping.py and review.py undo the transforms approximately. Values to tenths permit arithmetic checks only.
- Order is by numbered window within a letter. Rank 1 is largest, including for gap. The latter is centre distance and is not empty space. Angle is the difference in degrees between shoulder-to-hand and shoulder-to-mark directions. Prev/next deltas are current minus neighbour. First pass skips missing windows cyclically (1, 2, 17, 27, 40, 50). Second pass only compares consecutive audited windows, ranks within the local group. Uniform jitter uses 1,000 draws per row with seed 23601. Percentiles are descriptive, not confidence intervals.
- The second pass is an unmasked, selected review and does not replace the first. Leo 39 changes landmarks to the previous distinct figure, 28 is standing, 43 leaning and 6 next. The original points for 39 cannot identify one person securely. Pisces 38 originally placed the hand near the elbow. Scorpio 31 originally put the hand too close to the star. The window numbers are locations, not persistent anatomical IDs.
- Path sums distances between successive vertices. Chord joins first to last. Tentative traces are geometric approximations, may include rays, limbs or background and do not establish ink continuity. Overlap means contours cannot be separated, adjacent means proximity, faint and ambiguous signal uncertain boundaries, gap indicates apparent separation. No reliable crossing counts or complete break maps were obtained. Blank traces are missing. No ranks of true threads are available. No scale normalization across rings or hypothesis test.
- Source scans are Yale University Library, Beinecke MS 408. See fetch.py and hashes.txt for exact IIIF identifiers and files. Only cropped illustrations with research annotations and masked rating sheets are included.
