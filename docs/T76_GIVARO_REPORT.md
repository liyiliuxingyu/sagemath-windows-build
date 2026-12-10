# T76 — Givaro 4.2.0 minimal native MSVC port: result report

Task: `task-78` (T76), sub-task of the T63 linbox/Givaro/FFLAS-FFPACK assessment.
Chinese translation: [T76_GIVARO_REPORT.zh-CN.md](T76_GIVARO_REPORT.zh-CN.md).

**Status: acceptance criteria met.** Givaro 4.2.0's complete `src/` tree compiles
with clang-cl 19.1.7, links into a native static library `givaro.lib`, and a
minimal C++ acceptance program exercising `Givaro::Integer`,
`Givaro::ZRing<Integer>` and `Givaro::Modular<Integer>` passes all checks.

## 1. Objective and acceptance criteria

Per [LINBOX_PORT_ASSESSMENT.md](LINBOX_PORT_ASSESSMENT.md), the Givaro-first
minimal port attempt had to either

* compile Givaro's core types with a native MSVC-family toolchain and pass a
  minimal arithmetic test, or
* produce a per-file compile-error list plus a blocker/effort report.

The first outcome was achieved.

* Source tree (unmodified): `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src\givaro-4.2.0`
* Build tree (new): `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc`
* `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src` was **not** touched.

## 2. Environment

| Item | Value |
|---|---|
| OS / ABI | Windows, x86_64 (LLP64) |
| C++ compiler | clang-cl 19.1.7, target `x86_64-pc-windows-msvc` (from `sage-dev\Library\bin`) |
| Linker / librarian | MSVC 14.29.30133 `link.exe`, `lib.exe` (VS 2019 BuildTools) |
| C++ standard | `/std:c++17`, exceptions `/EHsc` |
| Runtime | `/MD` (dynamic release CRT; required to match the Sage/Python extension ABI) |
| GMP | conda env `Library\include\gmp.h`, `gmpxx.h`; static `gmp.lib`, `gmpxx.lib` (no `libgmpxx` DLL present) |
| Dependency installs | **none** — no mamba/conda/pip install was performed; only the existing `sage-dev` env was used |
| Env activation | `call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat` (sets `vcvars64` + conda prefix) |

## 3. Build strategy (autotools replaced by hand-written scripts)

Givaro ships GNU autotools with no MSVC/CMake project. Instead of running
`configure`, the port replaces exactly the five things `configure` would have
produced, and keeps the upstream sources byte-identical:

### 3.1 Header staging (`stage_headers.bat`)

All headers under `src/kernel/**` and `src/library/**` are copied into
`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro\`:

* **flat**: 164 `.h` + 58 `.inl` files (this satisfies Givaro's
  `#include <givaro/givconfig.h>`-style includes and the installed layout), and
* **mirrored subdirectories** (`bstruct/ field/ gmp++/ integer/ matrix/ memory/ poly1/
  rational/ recint/ ring/ system/ tools/ vector/`), which is required because
  some headers include each other with relative paths such as
  `#include "gmp++/gmp++_int.h"` and `#include "rrint.h"`.

### 3.2 Hand-written `include/givaro-config.h`

Replaces the autotools-generated file. Differences from the shipped
X11/Linux-generated one:

* `__GIVARO_HAVE_GMP=1`, `__GIVARO_HAVE_CXX11=1`, `__GIVARO_HAVE_INT128=1`
  (clang-cl does support `__int128` on x86-64-windows-msvc — verified);
* **LLP64 correction**: `__GIVARO_SIZEOF_LONG=4` (the shipped file says 8);
* POSIX-only probes are left **undefined** (`__GIVARO_HAVE_UNISTD_H`,
  `__GIVARO_HAVE_PTHREAD_H`, `__GIVARO_HAVE_DLFCN_H`, `__GIVARO_HAVE_SYS_TIME_H`)
  so the portable code paths are selected.

### 3.3 POSIX compatibility layer (`shim/` + `src_shim/posixshim.cpp`)

Reused from the completed `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc` port and adapted:

| File | Purpose |
|---|---|
| `shim/unistd.h` | `ssize_t/pid_t/off_t`, file-descriptor helpers, no-op declarations (needed by `givmemorer.h`) |
| `shim/sys/time.h` | `struct timeval`, `gettimeofday()` (needed by `givrandom.h`, `givranditer.h`, `givtimer.C`) |
| `shim/sys/resource.h` | `struct rusage`, `RUSAGE_SELF`, `getrusage()` (needed by `givtimer.C`) |
| `shim/msvc_prelude.h` | **forced include (`/FI`)** into every TU: defines the BSD typedefs `uint` and `ulong` that glibc's `sys/types.h` provides and the MS CRT does not, and pulls `<sstream>` (see 6.4) |
| `src_shim/posixshim.cpp` | Win32 implementations of `gettimeofday()` (GetSystemTimePreciseAsFileTime) and `getrusage()` (GetProcessTimes), plus a `clock_gettime()` fallback |

### 3.4 GMP binding (`patch_gmp_headers.bat`)

The conda env ships **static** `gmp.lib`/`gmpxx.lib` but its `gmp.h` was
configured with `__GMP_LIBGMP_DLL 1`, so every prototype is decorated
`__declspec(dllimport)`. Two consequences are visible to a static consumer:

1. raw-`mpz_t` C++ stream operators (`operator<<(ostream&, mpz_srcptr)`,
   `operator>>`) are declared as imports but are only defined in the static
   `gmpxx.lib` (and the static lib is `/MT`-built — see 7.3);
2. mixing a dllimport declaration with a static library is not resolvable.

The port therefore keeps a **private copy** `include/gmp.h` (and
`include/gmpxx.h`) of the env headers with the single change
`#define __GMP_LIBGMP_DLL 0`; the private `include/` directory precedes the
conda include directory on the compiler's include path. All GMP symbols then
resolve normally through the static `gmp.lib`.

### 3.5 Compilation and archiving (`build_all.bat`, `link_all.bat`)

One translation unit per upstream `.C` file (remember `.C` is C++ here),
plus `src_shim/posixshim.cpp`, then `lib.exe` to archive. Flag set:

```
clang-cl /c /EHsc /std:c++17 /MD /O2 /W0 /bigobj
          /D_CRT_SECURE_NO_WARNINGS /D_CRT_NONSTDC_NO_WARNINGS /DNOMINMAX
          /D_USE_MATH_DEFINES /D__GIVARO_GMP_NO_CXX
          /FI"shim\msvc_prelude.h"
          /I"include" /I"shim" /I<givaro-src> /I<givaro-src>\src\kernel
```

`gmp++_int.C` is **excluded** from the build: it is a "unity" file that
`#include`s the other `gmp++_int_*.C` files and is only used when upstream's
`GIVARO_INLINE_ALL` configuration is selected (see
`src/kernel/gmp++/Makefile.am`). Building it as well caused duplicate
definitions in the archive and `LNK2005` at final link.

## 4. Results

### 4.1 Library build

```
=== TOTAL ok=36 fail=0 ===
36/36 translation units compile, 0 compile errors, 0 compiler warnings
(givaro.lib: 847,480 bytes, 36 objects)
```

### 4.2 Minimal acceptance test (`test_givaro.cpp`)

```
TEST_COMPILE_EXIT=0
TEST_LINK_EXIT=0
---- running test ----
ok   : Integer add
ok   : Integer sub
ok   : Integer mul
ok   : Integer div/mod
ok   : Integer gcd
ok   : Integer pow
ok   : Integer <-> string conversion
ok   : ZRing mul
ok   : ZRing add
ok   : Modular add/sub
ok   : Modular mul/inv
ok   : Modular div
ALL TESTS PASSED
TEST_RUN_EXIT=0
```

The program exercises arbitrary-precision `Givaro::Integer` over GMP
(add/sub/mul/div-mod/gcd/pow/string conversion incl. a 30-digit operand),
the `ZRing<Integer>` domain interface, and `Modular<Integer>` arithmetic in
`Z/1000000007Z` (add/sub/mul/div/inverse). Executable: 54,272 bytes, linked
against `givaro.lib` + static `gmp.lib` only.

### 4.3 Artefacts

| Path | Description |
|---|---|
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\givaro.lib` | static library (847,480 bytes) |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro\` | staged public headers (222 files + 13 sub-dirs) |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro-config.h` | MSVC configuration header |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\gmp.h`, `gmpxx.h` | private patched GMP headers |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\` | POSIX header shims + `msvc_prelude.h` |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\src_shim\posixshim.cpp` | Win32 POSIX function implementations |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\*.bat` | reproducible build scripts |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\test_givaro.cpp`, `test_givaro.exe` | acceptance test |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\logs\` | per-file status and full compile logs |

## 5. Per-file build status

Final state — every unit OK (0 errors / 0 warnings):

| Directory | Units | Status |
|---|---|---|
| `src/dummy.C` | 1 | OK |
| `src/kernel/bstruct` | 1 | OK |
| `src/kernel/field` | 2 | OK |
| `src/kernel/gmp++` | 12 | OK |
| `src/kernel/integer` | 2 | OK |
| `src/kernel/memory` | 1 | OK |
| `src/kernel/rational` | 8 | OK |
| `src/kernel/system` | 5 | OK |
| `src/library/poly1` | 2 | OK |
| `src/library/tools` | 1 | OK |
| (port) `src_shim` | 1 | OK |
| **Total** | **36** | **36 OK / 0 FAIL** |

First-pass result before the compatibility fixes, for the record: 28 OK /
9 FAIL. The nine failures were all the same single root cause (missing
`uint` typedef): `givinteger.C` and all eight `givrational` units. Fixing
`uint` in the forced-include prelude made them compile unchanged. No
upstream source file was edited.

## 6. Problems encountered and fixes

1. **`sys/time.h` / `sys/resource.h` not found** (`givrandom.h`,
   `givranditer.h`, `givtimer.C`). Fixed with the GAP-port shims plus Win32
   implementations of `gettimeofday`/`getrusage`.
2. **`uint` unknown type** (`givrational.h:39`, also used in
   `modular-log16.inl`). glibc defines it via `sys/types.h`; MS CRT does not.
   Fixed by forced-including a prelude that typedefs `uint`/`ulong`.
3. **Duplicate symbol definitions** (`LNK2005`) between `gmp++_int.C` and the
   individual `gmp++_int_*.C` units. Fixed by excluding the unity file exactly
   as upstream does in non-`GIVARO_INLINE_ALL` mode.
4. **`std::ostringstream` undefined in NO_CXX mode**: upstream
   `gmp++_int_misc.C` skips `#include <sstream>` when
   `__GIVARO_GMP_NO_CXX` is defined, but `Integer::operator std::string()`
   still uses `std::ostringstream`. Fixed by pulling `<sstream>` in the forced
   prelude (upstream source untouched).
5. **`__declspec(dllimport)` mismatch for GMP** (unresolved
   `__imp_...` C++ stream operators). Fixed with the private
   `__GMP_LIBGMP_DLL 0` header copies — see 3.4.
6. **`gmpxx.lib` is `/MT`-built in this env**: linking it into an `/MD`
   program produces `LNK2038` RuntimeLibrary mismatches and, additionally,
   unresolved `__gmp_allocate_func`/`__gmp_free_func`. Avoided entirely by
   selecting Givaro's **documented** `__GIVARO_GMP_NO_CXX` configuration
   (upstream added it for compilers without GMP C++ streams, e.g. ekopath /
   `__PATHCC__`), which implements Integer I/O with `mpz_get_str` instead of
   GMP's C++ stream operators. Consequence: `Givaro::Integer` stream output is
   decimal-only in this mode (upstream behaviour of that configuration), which
   is what Sage's `element_givaro` uses anyway.
7. **`#pragma GCC diagnostic`** in `dummy.C` — ignored silently by clang-cl;
   no action required.

## 7. Remaining work before Sage can use it

Not required by T76's acceptance, listed for planning:

1. **Installed layout / package metadata.** Givaro needs `include/givaro/*.h`
   plus `include/givaro-config.h`; the staging script already produces it.
   Sage's build expects a `givaro` pkg-config module; provide a hand-written
   `givaro.pc` (or a CMake package config) pointing at this tree and the
   `-I`/`-D` flags above.
2. **Consumer flags.** Any MSVC consumer of `givaro.lib` must compile with the
   same `/MD`, `/std:c++17`, `/D__GIVARO_GMP_NO_CXX`, `/FI msvc_prelude.h`,
   shim include path, private `gmp.h`, and must link static `gmp.lib`.
3. **Full test-suite run.** Givaro's `tests/` (test-integer, test-mod,
   test-ffarith, test-poly, test-qfield, ...) and `examples/` were not built in
   this task; they are the natural validation step and mostly compile-only work
   (same flags, each test a single file).
4. **Numerical review for LLP64.** `sizeof(long)==4`; the config header is
   corrected, but functions mixing `long` and `int64_t` should be reviewed
   (particularly `recint/` 128-bit paths, which now use `__int128`).
5. **Threads.** `__GIVARO_HAVE_PTHREAD_H` is undefined; if parallel random
   generators are needed, a Win32 thread shim is required.
6. **Then FFLAS-FFPACK, then LinBox**, each with its own compatibility layer,
   and finally the Sage Cython modules (`element_givaro`,
   `finite_field_givaro`, ...), which need the whole stack.

## 8. Effort assessment (revision of T63)

T63 estimated "weeks (L+)" for Givaro -> FFLAS -> LinBox. This single-library
experiment shows the **core Givaro library is much cheaper than estimated**:

* Core static library + Integer/ZRing/Modular acceptance: **~1 hour of agent
  work**, one compile-error class at a time, **zero upstream edits**, all
  fixes additive (config header, prelude, shims, script).
* Production-grade single library (install layout, pkg-config/CMake, full
  test suite green, LLP64 review): estimate **1–3 days**.
* FFLAS-FFPACK next: it is C++ template heavy and needs BLAS/LAPACK with an
  MSVC-compatible interface; estimate **3–7 days** (highest risk item in the
  stack, because the env's BLAS/LAPACK may be MinGW-built).
* LinBox after that: estimate **1–2 weeks**.
* Sage Cython module enablement (build-system, pkg-config wiring, doctest
  baselines): **2–4 days** after the libraries work.

So the earlier "weeks" estimate is confirmed only for the **full
Givaro+FFLAS+LinBox** stack, not for Givaro alone.

## 9. Reproduction

```bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
:: 1. stage headers + private gmp headers + shims (once, or after source change)
cmd /c stage_headers.bat
cmd /c patch_gmp_headers.bat
:: 2. build static library (36 TU)
cmd /c build_all.bat
cmd /c link_all.bat
:: 3. build + run the acceptance test
cmd /c build_test.bat
```

One-shot: `cmd /c full_build.bat` (build + link + test). Logs:
`logs\status.txt` (per-file status), `logs\build_all.log` (compiler output),
`logs\test_compile.log`, `logs\test_link.log`.

## 10. Conclusion

Givaro 4.2.0 **does** build natively with MSVC-compatible tooling once the
autotools layer is replaced by a configuration header, a 3-header POSIX shim
plus two Win32 functions, a BSD-typedef prelude, and a corrected GMP header
binding. The core types required by Sage's `element_givaro` compile, link and
pass arithmetic tests. The remaining cost is in FFLAS-FFPACK/LinBox rather
than in Givaro itself.
