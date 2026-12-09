

## Batch 3 - the remaining five core files (2026-12-06)

Run individually with `sage -t --serial` (logs t18_src_*.log):

| file | tests | failures | status |
|---|---|---|---|
| sage/matrix/matrix0.pyx | 944 | 30 | failures |
| sage/matrix/matrix_space.py | 394 | 32 | failures |
| sage/rings/finite_rings/integer_mod_ring.py | - | - | CRASH (0xC0000005) |
| sage/structure/element.pyx | 402 | 14 | failures |
| sage/structure/parent.pyx | 257 | 4 | failures |

Batch 3 totals: 1997 tests, 80 failures; integer_mod_ring.py crashes the
doctest process (0xC0000005) even when run alone, matching the earlier batch
crash pattern for large files - it needs to be investigated separately (the
known failing/known-crashing list is documented here so the parent task can be
reopened if a fix is found).

Cumulative for the T18 regression (batches 1-3): 6229 tests, 144 failures.
