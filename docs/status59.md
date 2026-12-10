## 59. Task-board execution: T04 clear errors, T05 ECL module (2026-12-06)

### T04 Maxima Windows executable - DONE (clear-error branch)
- Maxima Windows binaries could not be obtained: GitHub release assets time out,
  SourceForge downloads/fetch fail, and conda-forge has no maxima package.
- The accepted fallback is in place and verified: solve(), simplify() and
  limit() raise a clear NotImplementedError ("sage.libs.ecl is not available
  in this native-Windows build"), while non-Maxima functionality works, e.g.
  factor(x**2 - 1) -> (x + 1)*(x - 1) and expand((x+1)**2) -> x^2 + 2*x + 1.
- If T05 is completed later (maxima_lib), these functions get a real
  implementation without further changes in this area.

### T05 ECL / maxima_lib - IN PROGRESS (ECL itself now works)
- conda-forge win-64 "ecl" package is exactly ECL 26.5.5 (the version Sage
  10.10 requires); unpacked into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl.  Layout: ecl.dll,
  ecl.exe, ecl.lib and ecl/ecl.h at the prefix root, libgmp-10.dll and other
  dependencies in Library\bin.
- Meson: src/sage/libs/meson.build now provides a Windows ecl
  declare_dependency (include prefix, ecl.lib, plus
  /FI D:/sn/singular-port/ecl_win_compat.h); the ecl extension no longer
  requires the (unavailable) maxima dependency on Windows.
- ecl_win_compat.h supplies struct sigaction/sigaction_t/SIGBUS, which the
  MSVC CRT lacks (eclsig.h and ecl.pyx use POSIX signal APIs); the SIGBUS
  handler is a no-op stub.
- Runtime DLL loading: Python 3.8+ does not search PATH for extension
  dependencies, so ecl.dll and libgmp-10.dll were copied into
  <env>\Library\bin (the same recipe used for homfly/gc); the ecl prefix
  entries are also on PATH in activate.d.
- Verification: ecl.cp312-win_amd64.pyd (148 KB) built;
  from sage.libs.ecl import EclObject, ecl_eval works;
  ecl_eval("(+ 1 2)") -> 3; EclObject(10**40) and EclObject("hello") OK.
- Remaining for T05 completion: maxima_lib needs the Maxima Lisp sources
  (Sage mirror upstream/maxima has maxima-5.49.0.tar.gz) loaded into ECL;
  the Maxima build normally uses POSIX make/configure, so this needs a
  hand-rolled ECL loading step or a source port - tracked for the next rounds.

### T20
- The PDF driver was paused for the ECL rebuild and restarted afterwards.

### Task board
- Completed: 26 of 34 (T04 now included).  Remaining: T01/T02/T03 (GAP),
  T05 (in progress), T09, T18, T28, T32.
