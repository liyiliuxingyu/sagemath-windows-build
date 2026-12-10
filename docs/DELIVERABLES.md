# Deliverables index (Sage 10.10 native-Windows port, 2026-12-06)

## Status

- Task board: 31 of 34 tasks completed (TASK_BOARD_FINAL.md).
- Open/blocked: T02, T03 (GAP runtime), T28 (upstream all.py, depends on T02).
- Root cause for the blocked trio: official GAP 4.16.1 Windows build is
  MSYS2/Cygwin-based (libgap.dll depends on cygwin1.dll), so libgap cannot be
  initialised in the native Python process.  See BLOCKED_REPORT.md and
  FINAL_BLOCKED_ASSESSMENT.md.

## Primary documents

| file | contents |
|---|---|
| STATUS.md | full porting log (sections 1-81, session work in 55-81) |
| HANDOFF.md | running handoff bullets, pitfalls and last actions |
| FINAL_REPORT.md | final status: what works, key fixes, blockers, environment |
| FINAL_BLOCKED_ASSESSMENT.md | blocked-task analysis, evidence chain, future options |
| TASK_BOARD_FINAL.md | live task board snapshot (34 tasks, 31 completed) |
| CAPABILITY_MATRIX.md / capability_matrix.json | 139 sage.features: 91 present / 46 absent |
| T18_REGRESSION.md | doctest regression batches (6229 tests / 144 failures) |
| BLOCKED_REPORT.md | T02/T03/T28 root cause, evidence, alternatives |
| T01_GAP_PLAN.md | GAP acquisition/installation and binary-link plan |
| T05_MAXIMA_LIB.md | Maxima/ECL build & maxima_lib wiring |
| T09_CONPTY.md | ConPTY backend for interactive processes |
| HANDOVER.md | environment, usage, known limitations, next steps |

## Verification logs

| file | result |
|---|---|
| FINAL_VERIFY.log | sage.all smoke test: var/expand/factor/integral/matrix/GF/graph, maxima_lib, ecl, ConPTY |
| CLI_TEST.log | sage --version 10.10; sage -c integral/GF/matrix output |
| PORT_DOCTOR.log | port.py doctor: all toolchain checks OK |
| PORT_VERIFY_QUICK.log | port.py verify --quick: libhomfly/coxeter3 True |
| docs_build/pdf_all.log | T20 PDF driver progress (13+/111 built, failures logged) |

## Scripts / tooling

- port.py (doctor / verify / build / clean / docs / pdf)
- env_sage_dev.bat (environment activation; use this)
- run_fullbuild.bat (reconfigure + meson compile)
- build_docs_batch.py, t20_pdf_all.py (documentation builds)
- build_capability.py, format_capability.py (capability matrix)
- run_t18_*.bat, patch_*.py (regression runs and documented local patches)
- D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\: custom library prefixes (ecl, ecm, ffmpeg, imagemagick,
  jmol, homfly, braiding, coxeter3, mcqd, sirocco, lcalc, maxima, gap, tex-alt,
  7zip, innoextract), plus gap_built_pyd (backed-up GAP extension modules)


## Update 2026-12-07 (task board T33+ complete)

- T33 PARI/GP interface fixed (isolated GCC PARI runtime + ConPTYSpawn).
- T34 sage.features enumeration fixed; capability matrix regenerated
  (139 features / 103 present / 34 absent).
- T35 doctest regression fixed (misc/rings batch: cachefunc 856, functional
  426, rational 581, integer_ring 227 tests all pass; several Windows bugs
  fixed: cython output, FileCache paths, use_fork fallback, cypari2 error
  propagation, NumPy2 int64 interfaces).
- T36 native GAP Process/Exec implemented (CreateProcessA + GAP PATH parsing
  + fd-level doctest capture); element/util/libgap GAP doctests all pass.
- T37 no Cygwin/msys dependency in any of the 563 built extension modules.
- T38 GAP lifecycle scenarios rc=0, pexpect quit/restart OK.
- T39-T42 module/component strategy documented; padic_relaxed_element built;
  matrix_cyclo_dense decoupled from linbox path so sage.modular works.
- T43 capability matrix regenerated.
- T44 documentation: 25 book-level PDF manuals built, offline MathJax
  (1401 local refs, 0 CDN), docbuild CLI works.
- T45 sage CLI compatibility commands verified.
- T46 final verification: port.py verify --quick/--full RC=0, version 10.10,
  smoke tests, GAP and GP doctests pass.
- T47 optional libraries: lrcalc and cvxopt installed via pip and their
  features now present; remaining absences are external programs/heavy C
  libraries/data packages (documented in CAPABILITY_MATRIX.md).
- T48 documented limitation: libSingular/factory multivariate high-degree
  factorisation returns input for some reducible polynomials (gap.py
  docstring doctests affected); native factory algorithm issue, out of scope.

Known Windows-port limitations are collected in CAPABILITY_MATRIX.md and
STATUS.md sections 83-98.
