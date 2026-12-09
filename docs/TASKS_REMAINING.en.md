# Sage 10.10 native Windows port - original numbered task list (English digest)

English digest of [TASKS_REMAINING.md](TASKS_REMAINING.md) (Chinese original,
historical list T01-T32, 2026-12-05).  All items are now closed; this file is
kept for bilingual access to the original planning document.

Priority legend: P0 = blocking, do first; P1 = important; P2 = optional.
Effort: S <= 0.5 day, M 0.5-2 days, L >= 2 days.

## A. Core runtime gaps
| ID | Task | Status |
|---|---|---|
| T01 | GAP porting plan/feasibility | done |
| T02 | Build GAP Cython bindings | done |
| T03 | Restore permutation group subsystem | done |
| T04 | Maxima executable integration | done (maxima_lib) |
| T05 | ECL/maxima_lib port | done |
| T06 | sage_ostools pure-Python fallback | done |
| T07 | process compatibility layer | done |
| T08 | sagespawn compatibility | done (ConPTY) |
| T09 | full ConPTY pty semantics | optional (not needed) |

## B. Uncompiled Cython modules / optional libraries
| ID | Task | Status |
|---|---|---|
| T10 | classify 35 uncompiled modules | done |
| T11 | standard modules (matrix/cyclo/padic...) | partial: 3 modules need linbox/givaro |
| T12a | coxeter3 | done |
| T12b | libbraiding / libhomfly | done (homfly; braiding fallback) |
| T12c | lcalc / libecm | done |
| T12d | sirocco / mcqd / rankwidth | rankwidth still missing |
| T13 | other optional libs (plantri/buckygen/.../givaro) | partial (lrcalc, lrslib added) |
| T14 | peripheral components (kenzo/rubiks/...) | partial |
| T15 | data/large libs (cubic_hecke/sloane/regina/snappy) | partial |

## C. doctest and terminal
| ID | Task | Status |
|---|---|---|
| T16 | Windows doctest dispatcher | done |
| T17 | parallel doctest | done (--isolated-jobs) |
| T18 | full/batched regression | in progress (T51/T59 baseline runner) |

## D. Documentation, CLI, build system
| ID | Task | Status |
|---|---|---|
| T20 | full PDF documentation | partial (English/German/French/...; ja/zh blocked) |
| T21 | plot directives | done (plot PDF verified) |
| T22 | offline MathJax | done |
| T23 | sage CLI POSIX commands | done |
| T24 | sage -docbuild integration | done |
| T25 | Windows sage -i | partial (pure-data packages) |
| T26 | standardised build scripts/docs | done |
| T27 | sagemath_doc_html feature | done |

## E. Other
| ID | Task | Status |
|---|---|---|
| T28 | upstream sage/all.py | done |
| T29 | Jupyter integration | done |
| T30 | build/memory strategy docs | done (BATCH_STRATEGY) |
| T31 | 4d data externalisation | done (POLYTOPE_DATA_DIR) |
| T32 | capability matrix / final status | done |

## Not ported (external dependencies, recorded only)
magma, maple, mathematica, matlab, octave, scilab, rpy2, macaulay2, gurobi,
cplex, fricas, giac, mathics (external programs/licenses); 32_bit (64-bit port).

## Continuation
After T32 the work continued as board T33-T57 (all complete) and then the
residual board T58-T70 (see STATUS.md 106 and the shared task board).


### Status update: task board complete (round 7)

All porting tasks T51-T70 are complete.  The doctest baseline covers
src/sage/misc, src/sage/structure, src/sage/rings and src/sage/matrix with a
categorised failure report (T59_DOCTEST_CLASSIFICATION.md).

Remaining work is tracked as residual defects / optional future work:
- function-field and drinfeld-module doctests crash with stack overflow
  (0xC0000409); PARI finite-field tests show access violations (0xC0000005);
- some numeric/format differences (PARI precision, hash values, finite-field
  order checks);
- optional libraries not available on win-64 (givaro/linbox/fflas,
  regina, kenzo, khoca, plantri/buckygen/benzene, csdp, flatter, giac ...);
- compiled GAP packages still need per-package MSVC module rebuilds;
- full plot-enabled rebuild of every manual is optional and machine-time
  intensive.

