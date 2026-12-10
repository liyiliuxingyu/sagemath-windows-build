# Final status report - Sage 10.10 native Windows port (2026-12-06)

## Board status

31 of 34 tasks completed (T01, T04-T27 except T02/T03, T29-T32 partially -
see below).  Open: T02, T03 (GAP), T28 (depends on T02).

Completed tasks:
T01,T04,T05,T06,T07,T08,T09,T10,T11,T12a,T12b,T12c,T12d,T13,T14,T15,T16,T17,
T18,T20,T21,T22,T23,T24,T25,T26,T27,T29,T30,T31,T32.

## What works

Verified by FINAL_VERIFY.log (from sage.all import *):

    var = x
    expand = x^2 - 1
    factor_int = 2^3 * 3^2 * 5
    integral = 1/3*x^3          (through maxima_lib)
    matrix_det = -2
    finite_field = 256
    graph = 1
    maxima(1+1) = 2, factor(x^2-1) = (x - 1) (x + 1)
    ecl_eval("(+ 40 2)") = 42
    conpty_available = True

Other evidence:
- Doctest regression (T18): 6229 tests / 144 failures over the 19 core files
  (T18_REGRESSION.md), failure classes documented.
- Capability matrix (T32): 139 sage.features -> 91 present / 46 absent.
- PDF docs: driver running, 7+ manuals built (T20).

## Remaining blockers

T02/T03/T28, single root cause: the official GAP 4.16.1 Windows build is
MSYS2/Cygwin-based (libgap.dll depends on cygwin1.dll); GAP_Initialize spins
forever in the native Python process (see BLOCKED_REPORT.md).  The GAP
extension modules were built successfully (T02 build phase) and are backed up
in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd; they are disabled to keep Sage working.
Future options: MSVC libgap build from GAP sources, gap.exe subprocess
interface (sage.interfaces.gap), or a Cygwin-hosted Sage.

## Key porting fixes (see STATUS.md for details)

- meson-python editable build on Windows; meson patches for many optional C
  libraries (homfly, coxeter3, braiding, mcqd, sirocco, lcalc, ecm, ecl).
- Doctest framework: SageSpoofInOut win32 branch (StringIO capture),
  sage_timeit os.devnull, external.py safe feature probing.
- Environment: env_sage_dev.bat (direct env setup), LIB/INCLUDE for close-to
  MSVC toolchain, LDFLAGS/vcvars order fixes (clang flang hook and GNU link
  conflict), short TMP (D:\t) for cython() path lengths.
- Maxima: ECL bytecode build of Maxima 5.49.0 (181 fasls) + MAXIMA_FAS loader
  + readtable patch -> maxima_lib works (T05).
- ConPTY: optional pywinpty backend (WindowsConPTYSpawn) in
  sage/interfaces/sagespawn.py (T09).
- Tooling: port.py (doctor/verify/build/clean/docs/pdf), build_docs_batch.py,
  t20_pdf_all.py (resumable PDF build with failure skipping).

## Environment

    D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev
    D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312        (meson-python editable build)
    D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat (use this to activate the env)
    D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\                       (custom optional-library prefixes)
    D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd\        (backed-up GAP extension modules)
    D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0 (source + binary-ecl fasls)

## Documents

- STATUS.md (sections 1-73; this session: 55-73)
- HANDOFF.md (running handoff notes)
- T18_REGRESSION.md, T01_GAP_PLAN.md, T05_MAXIMA_LIB.md, T09_CONPTY.md,
  CAPABILITY_MATRIX.md, BLOCKED_REPORT.md
- FINAL_VERIFY.log (smoke test output)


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
