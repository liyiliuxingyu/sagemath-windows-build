## 34. P2 follow-up: native Singular CLI and working pexpect interfaces (2026-12-05)

Discovery: the previous session ported Singular 4.4.0 as a shared library
(libSingular.dll, STATUS section 1) but never built the Singular command-line
executable.  Sage's pexpect-based "singular" interface therefore could not
work (it needs a Singular process), and src/sage/interfaces/singular.py had a
port patch `try: singular = Singular() except: singular = None`.

### Native Singular.exe (self-contained static build)
- Upstream sources: the CLI program is `bin_PROGRAMS = Singular` with
  sources `tesths.cc` + `utils.cc` in
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\Singular\.  (tesths.cc contains
  the real `int main` of Singular: siInit, option parsing, REPL/yyparse.)
- Build dir: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_build\
  scripts: build_cli_static.bat (first link), build_cli2.bat (patched
  fevoices), build_cli3.bat (patched cntrlc + install).
- Compile (clang-cl, MSVC ABI, /MD /O1 /std:c++14 /W0):
  /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG
  /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA, includes:
  subprojects/singular ({,Singular,Singular/svd,kernel,libpolys,
  libpolys/polys}), D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\{libpolys,include}, D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim,
  env Library\include.
- Link (static, self-contained exe): tesths.obj utils.obj xalloc_stubs.obj
  + dll_stage\libSingular.lib + dll_stage\libkernel.lib +
  dll_stage\libpolys.lib + dll_stage\factory.lib +
  dll_stage\singular_resources.lib + install\lib\omalloc.lib +
  flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib, /STACK:268435456
  -> Singular.exe (~4.7 MB).
- The static library used by the exe is a copy with two patched objects:
  cli_build\libSingular_cli.lib = dll_stage\libSingular.lib with
  fevoices.obj and cntrlc.obj replaced (see below).

### Singular source patches (in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular)
- Singular/tesths.cc: `extern "C" FILE* File_Log;` - fevoices.cc defines
  the variable with C linkage, the upstream declaration did not match.
- Singular/fevoices.cc feInitStdin: on _WIN32 force `p->sw = BI_stdin` so
  that the REPL prints its "> " prompt even when stdin is a pipe (without a
  pty isatty(0) is false and the REPL would silently read stdin as a file).
- Singular/cntrlc.cc init_signals: no-op on _WIN32 (POSIX sigaction setup
  only produced "Unable to init signal ..." startup warnings).

### Installation / environment
- install\bin\Singular.exe and env\Library\bin\Singular.exe.
- Resources: install\share\singular\LIB (11 MB) and
  install\share\factory (4 MB); found through the conda activation script
  env\etc\conda\activate.d\zz_singular_cli.bat which sets
    SINGULAR_BIN=<env>\Library\bin\Singular.exe
    SINGULARPATH=<install>\share\singular\LIB;<install>\share\factory

### Sage pexpect fix
- src/sage/interfaces/expect.py: new `WindowsSpawn(pexpect.popen_spawn.
  PopenSpawn)` class used by Expect._start() on win32 instead of SageSpawn
  (SageSpawn needs ptyprocess/ptys, unavailable on Windows).  Provides
  isalive/close/terminate/kill/setecho/_keep_alive/ptyproc stub, a blocking
  (bounded wait) read_nonblocking to avoid busy-spinning, child_fd for
  Expect._sendstr, and command-line splitting with quote stripping.
  The POSIX branch is unchanged and still uses SageSpawn.
- src/sage/interfaces/singular.py keeps its try/except singleton, which now
  succeeds.

### TOPCOM interface status
- src/sage/geometry/triangulation/point_configuration.py: new
  `_topcom_spawn()` helper (PopenSpawn on win32), `_TOPCOM_exec` skips the
  pty-only blank-line synchronisation read on win32, and `_have_TOPCOM`
  now catches StopIteration/EOFError/OSError/RuntimeError so that an
  unusable TOPCOM falls back to the internal triangulation engine.
- Finding: the TOPCOM 1.1.2 executables built in the previous session are
  not functional: every program fails its own input parsing (e.g.
  `points2placingtriang -v < examples/cube_2.dat` prints "error while
  reading point configuration", exit code 1) after the command-line banner.
  This is a pre-existing defect of the TOPCOM port, not of the new pexpect
  plumbing.  A minimal reproduction of TOPCOM's Matrix/Vector parser with
  mpq_class extraction was compiled and works under both clang-cl and cl, so
  the failure lies elsewhere in TOPCOM's read path and needs a separate
  investigation/rebuild.  Sage therefore detects TOPCOM as unusable and uses
  the internal engine (volume, triangulations etc. still work).

### Verification (from Sage, plain activate sage-dev)
- sage.features.singular.Singular().is_present() -> True
- singular('2+3') -> 5
- singular.eval('ring r=0,(x,y),lp; ideal I=x2-y, y2-x; std(I);') -> basis
- Ideal([x*y-1, (x-2)^2+(y-1)^2-1]).groebner_basis(algorithm='singular')
  matches the libsingular default result
- PointConfiguration(...).triangulate() -> internal engine; cube volume 8;
  cuboctahedron volume 20/3; `_have_TOPCOM()` -> False (graceful fallback)
- run_final_verify.bat remains ALL CHECKS PASSED.

### Remaining work on this front
- TOPCOM executables need a runtime fix (input parsing) in the TOPCOM port;
  once fixed, Sage will pick them up automatically through the new
  PopenSpawn-based interface (no further Sage changes expected).
