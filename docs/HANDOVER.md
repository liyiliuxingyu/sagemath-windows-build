# Sage 10.10 native-Windows port - handover notes

Date: 2026-12-06  (board: 31/34 tasks completed; T02/T03/T28 blocked)

## Environment

- Python env: D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev
- Sage source / build: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10 (meson-python editable build in build\cp312)
- Activate the environment with:  call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
  (bypasses the unreliable mamba activate; sets MSVC, LIB/INCLUDE, GAP/Maxima
  variables, short TMP=D:\t, etc.)
- Custom optional-library prefixes: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\*  (ecl, ecm, ffmpeg,
  imagemagick, jmol, homfly, braiding, coxeter3, mcqd, sirocco, lcalc,
  maxima source tree, gap installation, tex-alt, 7zip, innoextract).
- Maxima source + 181 ECL fasls: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0
- GAP artifacts (disabled): D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd (the official GAP
  Windows build is MSYS2/Cygwin-based; see BLOCKED_REPORT.md).

## How to use

    call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
    cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
    sage --version
    sage -c "print(integral(x*x, x)); print(GF(16).order())"
    python -c "from sage.all import *; print(factor(360))"

    :: rebuild after C/Cython changes:
    cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat
    :: tooling:
    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\port.py doctor|verify --quick|build|clean|docs|pdf

## Verified status (FINAL_VERIFY.log / CLI_TEST.log)

- sage --version -> 10.10
- sage -c "integral(x*x,x); GF(16).order(); matrix(...).det()" -> 1/3*x^3, 16, -2
- from sage.all import *: var, expand, factor, integral (via maxima_lib),
  matrix, GF, Graph, plot basics
- maxima_lib (T05): maxima(1+1)=2, factor(x^2-1)=(x-1)(x+1)
- ECL: ecl_eval("(+ 40 2)")=42
- ConPTY (T09): WindowsConPTYSpawn works (pywinpty)
- Doctests (T18): 6229 tests / 144 failures over 19 core files (categories in
  T18_REGRESSION.md).  Some large files crash the doctest runner
  (integer_mod_ring.py, 0xC0000005) - known limitation.
- Docs: HTML docs build; PDF driver building (8/111 at last check, 3 skipped
  failures - de/tutorial blocked by MiKTeX polyglossia version mismatch;
  box-drawing chars are sanitized by latexmk_lite.py).
- port.py doctor/verify --quick: both pass.

## Known limitations

- GAP (T02/T03/T28) - blocked: official GAP 4.16.1 Windows libgap.dll requires
  cygwin1.dll; GAP_Initialize hangs in the native Python process.  Extension
  modules were built but are backed up/disabled.  See BLOCKED_REPORT.md for
  three future options (native MSVC libgap build, gap.exe subprocess interface,
  Cygwin-hosted Sage).
- Import time is long (~4 minutes for sage.all) because Maxima loads at import.
- Some doctests fail due to port gaps (optional modules, maxima/gap behaviour
  differences) - documented in T18_REGRESSION.md and CAPABILITY_MATRIX.md.

## Where things are

- STATUS.md: full porting log (55-76 covers this session, more sections before)
- HANDOFF.md: running handoff bullets and pitfalls
- FINAL_REPORT.md, CAPABILITY_MATRIX.md, T18_REGRESSION.md, BLOCKED_REPORT.md,
  T01_GAP_PLAN.md, T05_MAXIMA_LIB.md, T09_CONPTY.md, FINAL_VERIFY.log,
  PORT_DOCTOR.log, PORT_VERIFY_QUICK.log, CLI_TEST.log
- Scripts: port.py, run_fullbuild.bat, env_sage_dev.bat, build_docs_batch.py,
  t20_pdf_all.py, build_capability.py/format_capability.py,
  run_t18_*.bat, patch_*.py (all local patches are documented in STATUS).

## Next steps for a future session

1. GAP: try a native MSVC libgap build from the GAP source tree shipped in the
   installer (src/), or wire sage.interfaces.gap to gap.exe via the ConPTY/
   WindowsSpawn infrastructure (gives a gap command but not libgap).
2. Continue the PDF driver (resumable; skips failures).
3. Investigate the 0xC0000005 doctest-runner crashes on large modules.
4. Restore an upstream-like sage/all.py (T28) once GAP is available.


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
