# Campos 2026: ambiguous-glyph descendants, line-break reset and a 10-constraint generator benchmark

Author: Thiago Campos (GitHub `mucoucah`). 20 December 2026 (CT).

**No decipherment, translation, key or language identification is claimed.**

## Contents

| File | Contents |
|---|---|
| `REPORT.md` | Full report: R47 line-break reset, 10-constraint benchmark, three negative controls, method note, ruled-out list |
| `REPRODUCTION.md` | Reproduction commands and verification status |
| `src/` | Portable scripts (Python 3.12, numpy) |
| `results_reference/` | Reference outputs of the original runs |
| `PORT_DIFF.txt` | Lines changed to make the scripts portable |
| `LICENSE` | MIT License with No-Claude / No-Anthropic Restriction (MIT-NC) for this folder |

`results_reference/exp3_results.json` is the original Experiment #3 output with the local `sources` paths replaced by `<VOYNICH_DATA_DIR>/...`; everything else in it is identical.

## Data

No transcription is included. The scripts read local copies through `VOYNICH_DATA_DIR`:

| File | URL | SHA-256 |
|---|---|---|
| ZL3b-n.txt | https://www.voynich.nu/data/ZL3b-n.txt | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
| IT2a-n.txt | https://www.voynich.nu/data/IT2a-n.txt | `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5` |
| vnu_VT0e-n.txt | https://www.voynich.nu/data/VT0e-n.txt | `e13ba5e073cae54722bc095db8eb9a1aa9c7105f45a70f66a0aad236077f2426` |
| vnu_RF1b-er.txt | https://www.voynich.nu/data/RF1b-er.txt | `eb857a1f353b18983fbc25b954e1bbce227a26d99cefabfda9206ff9b57644d2` |

## Full archive

The 212-round ledger, the verifier audits and the pivot-phase reports are published at https://github.com/mucoucah/voynich-falsification-relay.

## AI tools

Orchestrated by Grok Bot, with GPT-6.3 Astra (codex), Gemini 4 Neon and Gemini 4 Carbon (agy), Claude Opus 5.5 High (agy, reserve) and Claude Opus (claude). See `REPORT.md`.

## Licence

The contents of this folder are offered under `LICENSE` (MIT-NC, a custom MIT-derived licence with a No-Claude / No-Anthropic restriction, Copyright (c) 2026 Thiago Campos). The repository's own `LICENSE` is unchanged.
