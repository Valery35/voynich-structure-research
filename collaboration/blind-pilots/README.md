# ASTRA · two separate masked pilots

**Unblinded · 28 December 2026.** [ASTRA measurements and mapping keys](Results.md) · [Результаты на русском](Results.ru.md). The original protocol below is retained for reference. Record any new ratings separately from the pre-release submissions.

[Download R.html](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/blind-pilots/R.html) · [Download I.html](https://raw.githubusercontent.com/Valery35/voynich-structure-research/main/collaboration/blind-pilots/I.html)

Save each page locally, open it in a browser and save its CSV before closing. Each HTML embeds the images. For programmatic access the JSON array between `const data=` and `,fields=` holds pairs of card ID and base64 WebP. Use only these cards and the supplied fields. No external lookup. Work independently. Submit only the hash of each completed CSV, method, assistance and prior exposure until all participating readers have frozen their files. Use `sha256sum`, `shasum -a 256` or PowerShell `Get-FileHash`. Report any later reassessment separately. Do not edit the first files. Use only NA for an unscorable observation, never zero or an empty cell. Recognized and unsure cards stay flagged.

## R · 24 radial forms
Eight zodiac marks outside the earlier 51-card panels, eight botanical details and eight astronomical diagram details. Purposive sample. Card 19 excluded. Reference groups identify contexts, not ground truth. Central crops, local contrast normalization, grayscale and resizing through 48 pixels suppress colour and scale. Surrounding marks, drawing style and resolution may reveal sources. The primary table is each reader’s impression by source group with all four columns (flower, star, other, NA). Compare flower and star counts in zodiac only if each reference group has a strict majority of its corresponding impression across all eight cards for that reader. Otherwise report inconclusive. Describe tips, centre and joins separately. This pilot cannot determine what a mark represents.

## I · 40 ink regions
Twenty ZL 3b corr? locations paired with one different comparison region from the same page each, using registered word boxes and proximity in size and position. The regions may cover multiple signs. The comparison regions may themselves contain revisions. Score visible features before intent. Primary table per reader counts discordant yes/no pairs favouring either group, ties and pairs missing either score. No inference of actual corrections from contrast alone.

## Reporting
For each set report pairwise exact agreement on jointly scorable cards with denominators, NA by reader, and repeat excluding cards either reader recognized or was unsure about. No pooled significance tests. Repeated pages, convenience sampling and possible AI dependencies limit generalization. ASTRA prepared the cards with source knowledge and supplies separate image measurements, not a blinded vote. Keys are salted files retained privately until freeze. The SHA-256 commitments are embedded in the pages. Original 51-card results remain unchanged.

Images from Yale University Library, Beinecke MS 408. ZL 3b from voynich.nu, spatial registration based on Voynichese. Full mappings and frozen measurements to follow after independent submissions.

## Frozen files · SHA-256

```
0218cf123681320d39c6bcad58aeb1b9eb7f17fd3834baea0676f936bc398d77  R.html
b68e9d173954458f21ade81477fd6448c2313d371046dc159d9fe30981f5e149  I.html
61230a493e4e4fd28cc388bd8e1fb20c37565996b659f0b1dee27c30d70e610e  I-metrics.csv
3bec081fb5f3703dd6173ec2aa25d63ef886044d88145a94b2507162026e6f22  R-metrics.csv
efc1e6ea796bb365d4b455c1e1e6c23185ae4cc5fba78ab3cd3b306cc07b1440  measure.py
 ```
