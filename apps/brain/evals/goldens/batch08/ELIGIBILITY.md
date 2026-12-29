# Batch 8 queue eligibility

2026-12-29; batch 8 queue eligibility, produced at HEAD 2b9ef50; ids and counts only; no annotation made; reviewer rulings F1, F2 and F3 recorded in docs/TECH_DEBT.md

## Draw facts

- seed 20261228, count 10, hard 0; hard queue 0 positions, standard queue 50 positions.
- Command form, run from apps/brain: the draw with --seed 20261228 --count 10 --hard 0 --overdraw 5, output evals/goldens/batch08/draw.json.
- draw.json does not record the overdraw multiple (no overdraw key); 5 is recorded only in the command form above.
- draw.json sha256 58b53608a543fa3b4aeccfe62dc32213eec5473e8cbe49579e67cf46478747ef, 47406 bytes.

## Used-segment sources (counts)

- (a) gold items: 79 on 48 segments.
- (b) segment records batches 1-7: 48 (equal to the gold segments); exclusions batches 1-7: 70 distinct.
- (c) holdout: 0 items. (d) cassettes/gold: 48 segments; probe folders 2, 1, 2.

## Queue (50 positions)

| pos | segment | doc | verdict | reason |
| --: | --- | --- | --- | --- |
| 1 | C14-122 | C14 | ELIGIBLE | - |
| 2 | C14-056 | C14 | ELIGIBLE | - |
| 3 | E07-003 | E07 | ELIGIBLE | - |
| 4 | C03-097 | C03 | ELIGIBLE | - |
| 5 | C17-063 | C17 | ELIGIBLE | - |
| 6 | C18-001 | C18 | SKIPPED | OUTSIDE_DOC |
| 7 | C17-050 | C17 | ELIGIBLE | - |
| 8 | C14-132 | C14 | ELIGIBLE | - |
| 9 | C03-196 | C03 | ELIGIBLE | - |
| 10 | C05-004 | C05 | ELIGIBLE | - |
| 11 | C11-002 | C11 | ELIGIBLE | - |
| 12 | C06-087 | C06 | ELIGIBLE | - |
| 13 | C14-149 | C14 | ELIGIBLE | - |
| 14 | C06-071 | C06 | ELIGIBLE | - |
| 15 | C03-007 | C03 | ELIGIBLE | - |
| 16 | C02-062 | C02 | SKIPPED | EXCLUDED |
| 17 | C11-040 | C11 | ELIGIBLE | - |
| 18 | C14-040 | C14 | SKIPPED | GOLD |
| 19 | C06-120 | C06 | ELIGIBLE | - |
| 20 | E08-029 | E08 | ELIGIBLE | - |
| 21 | C03-174 | C03 | ELIGIBLE | - |
| 22 | C02-059 | C02 | ELIGIBLE | - |
| 23 | C03-172 | C03 | ELIGIBLE | - |
| 24 | C06-067 | C06 | ELIGIBLE | - |
| 25 | C06-115 | C06 | ELIGIBLE | - |
| 26 | C05-048 | C05 | ELIGIBLE | - |
| 27 | C13-032 | C13 | ELIGIBLE | - |
| 28 | C02-052 | C02 | ELIGIBLE | - |
| 29 | C15-025 | C15 | SKIPPED | OUTSIDE_DOC |
| 30 | C05-027 | C05 | SKIPPED | GOLD |
| 31 | C03-070 | C03 | ELIGIBLE | - |
| 32 | C05-025 | C05 | ELIGIBLE | - |
| 33 | C02-076 | C02 | ELIGIBLE | - |
| 34 | C03-177 | C03 | ELIGIBLE | - |
| 35 | E08-051 | E08 | ELIGIBLE | - |
| 36 | C05-005 | C05 | ELIGIBLE | - |
| 37 | C03-105 | C03 | ELIGIBLE | - |
| 38 | C06-064 | C06 | ELIGIBLE | - |
| 39 | C05-065 | C05 | ELIGIBLE | - |
| 40 | C11-054 | C11 | ELIGIBLE | - |
| 41 | C02-087 | C02 | ELIGIBLE | - |
| 42 | C11-055 | C11 | ELIGIBLE | - |
| 43 | C15-049 | C15 | SKIPPED | OUTSIDE_DOC |
| 44 | C11-066 | C11 | ELIGIBLE | - |
| 45 | C05-028 | C05 | ELIGIBLE | - |
| 46 | C02-055 | C02 | ELIGIBLE | - |
| 47 | C11-032 | C11 | ELIGIBLE | - |
| 48 | C11-063 | C11 | ELIGIBLE | - |
| 49 | C17-016 | C17 | ELIGIBLE | - |
| 50 | C06-040 | C06 | ELIGIBLE | - |

## Result

- Eligible: 44 of 50.
- First 10 eligible: 1 C14-122, 2 C14-056, 3 E07-003, 4 C03-097, 5 C17-063, 7 C17-050, 8 C14-132, 9 C03-196, 10 C05-004, 11 C11-002. No cassette exists for any.

## Fill rule (F1)

If a drawn segment has no usable obligation and the reviewer excludes it while annotating, walk on in queue order to the next ELIGIBLE position until 10 annotated items exist. Excluded segments are recorded in an exclusions file as in earlier batches. An excluded position is not counted as walked (batch 6 rule, batch07/PROPOSALS.md:27-29).

## Notes

- F3: draw.json is committed unedited, as the tool wrote it; its per-entry text key holds segment text, as in batches 1 to 7.
- Exclusion scope: some batch 4-7 exclusions have scope SUB-SENTENCE; batch 6 rule applied (any exclusion entry skips the segment). Only C02-062 is affected, and it comes from batches 1-3, which have no scope field.

## Exclusions file

- exclusions.json exists and is EMPTY (`[]`): no exclusions recorded before annotation.
- It exists because apps/brain/tests/evals/test_probe_conditions_v4.py:199-200 reads exclusions.json in every goldens/batch0* folder.
- Per fill rule F1 the reviewer records there any segment excluded while annotating. Ruling F4.
