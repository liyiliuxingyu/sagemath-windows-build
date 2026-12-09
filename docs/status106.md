## 106. New residual board T58-T70 and bilingual documentation system (goal round 1)

### New task board (P0/P1/P2 + DOC)
| task | priority | work |
|---|---|---|
| T58 | P0 | fix the 22 known doctest failures (Windows I/O/paths, POSIX tools, optional tools, pre-existing normalization) |
| T59 | P0 | full doctest baseline (batch3+ for all remaining src/sage directories, resumable) |
| T60 | P0 | root-cause fix for nondeterministic factory factorization (replace retry workaround) |
| T61 | P0 | interfaces_maxima: install maxima or mark expected-fail |
| T62 | P1 | GAP dynamic modules port (dynl.c Windows LoadLibrary branch) |
| T63 | P1 | linbox/givaro/fflas minimal viable port (7 Cython modules) |
| T64 | P1 | documentation PDFs: ja/zh engines + all-manual plot PDFs |
| T65 | P1 | remaining optional libraries/data by availability |
| T66 | P1 | Windows packaging/deployment |
| T67 | P2 | performance/stability hardening (loader patch integration, cache race) |
| T68 | P2 | retry-policy tuning + limitations cleanup |
| T69 | P2 | CI-ise run_verify |
| T70 | DOC | bilingual documentation system (English original + Chinese translation) |

### Bilingual documentation system (T70 - delivered in this round)
All explanation/usage documents now exist in an English original and a
Chinese translation, registered in `BILINGUAL_INDEX.md`:

| English | Chinese |
|---|---|
| README.md | README.zh-CN.md |
| USAGE.md | USAGE.zh-CN.md |
| ENVIRONMENT.md | ENVIRONMENT.zh-CN.md |
| LIMITATIONS.md | LIMITATIONS.zh-CN.md |
| PORT_BUILD.md | PORT_BUILD.zh-CN.md |
| BATCH_STRATEGY.en.md | BATCH_STRATEGY.md |
| HANDOFF.en.md | HANDOFF.md |
| STATUS.en.md | STATUS.md |
| TASKS_REMAINING.en.md | TASKS_REMAINING.md |
| CAPABILITY_MATRIX.md | CAPABILITY_MATRIX.zh-CN.md |

Maintenance rule (also in BILINGUAL_INDEX.md): every new document must be
added in both languages, with matching section structure and mutual links.

### T59 progress
- Batch 3 started: `src/sage/rings` (372 files) with the resumable driver
  (`run_doctest_baseline.py --include src/sage/rings --tag batch3`), running
  in the background; state continues in `doctest_baseline_state.json`.
