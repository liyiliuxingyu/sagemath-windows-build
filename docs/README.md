# SageMath 10.10 - native Windows (MSVC) port

Status: **usable native-Windows port** of SageMath 10.10, built with meson-python
and MSVC (clang-cl/cl) on a 4 GB Windows machine, without WSL/Cygwin/MSYS2.

## Quick start

```bat
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
set PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py doctor
python port.py verify --quick
python check_final.py
```

Expected: doctor all OK; verify prints `Sage 10.10` plus libhomfly/coxeter3 True;
check_final passes 30/31 (the only failure is the optional external `maxima`
binary; `maxima_lib` works).

## Documentation (bilingual)

Every explanation/usage document exists in an English original and a Chinese
translation.  Start with [BILINGUAL_INDEX.md](BILINGUAL_INDEX.md).

| English | 中文 |
|---|---|
| [README.md](README.md) | [README.zh-CN.md](README.zh-CN.md) |
| [USAGE.md](USAGE.md) | [USAGE.zh-CN.md](USAGE.zh-CN.md) |
| [ENVIRONMENT.md](ENVIRONMENT.md) | [ENVIRONMENT.zh-CN.md](ENVIRONMENT.zh-CN.md) |
| [LIMITATIONS.md](LIMITATIONS.md) | [LIMITATIONS.zh-CN.md](LIMITATIONS.zh-CN.md) |
| [PORT_BUILD.md](PORT_BUILD.md) | [PORT_BUILD.zh-CN.md](PORT_BUILD.zh-CN.md) |
| [BATCH_STRATEGY.en.md](BATCH_STRATEGY.en.md) | [BATCH_STRATEGY.md](BATCH_STRATEGY.md) |
| [HANDOFF.en.md](HANDOFF.en.md) | [HANDOFF.md](HANDOFF.md) |

Long-term engineering history: STATUS.md (Chinese, sections 1-105) with
English digests where needed; per-batch doctest reports:
[T18_REGRESSION_auto.md](T18_REGRESSION_auto.md).

## What works (highlights)

- Core algebra: integers/rationals/mpfr/complex, polynomials (QQ, GF, ZZ),
  p-adics, number fields, matrices, linear algebra.
- Singular (Groebner bases, primary decomposition, radical, ideal operations),
  libSingular with the NTL-consistent rebuild archives.
- PARI/GP through the GP pexpect/ConPTY interface and `libpari`.
- GAP 4.16.1 (libgap.dll + gap.exe) including `Exec`, packages and
  parameter groups; pure-GAP packages load (`LoadPackage`).
- Maxima/ECL via `maxima_lib` (symbolic calculus), sympy, flint, ntl, m4ri.
- Optional/native libraries: 4ti2, nauty, igraph, pycosat, primecountpy,
  cddlib, meataxe, eclib, fplll/fpylll, Normaliz/pyNormaliz, threejs,
  tachyon, SAT solvers, lrs, PALP, gfan, latte, msolve, tdlib, PPL/pplpy,
  lrcalc, cvxopt, lrslib.
- Databases: Cremona (full), Jones, KnotInfo, Matroids, polytopes,
  reflexive polytopes 4d (externalised data).
- Documentation: full HTML build, offline MathJax, PDF manuals (English,
  German, French, ...; plot-enabled PDFs verified).
- CLI/port tooling: `sage -t`, `sage --docbuild`, `port.py`, doctest baseline
  runner, capability matrix generator.

## Known limitations (summary; see LIMITATIONS.md)

- factory multivariate factorization over QQ is nondeterministic in this
  port (mitigated by a bounded retry inside `factor()` and the Singular
  interface).
- GAP dynamic modules are unsupported (`atlasrep`, `hap`, ... need compiled
  modules).
- linbox/givaro/fflas are not ported, so 7 Cython modules and some features
  are unavailable.
- Japanese/Chinese documentation PDFs need pLaTeX2e/CJK engines that the
  local MiKTeX 24.4 does not provide.
- External commercial/programs (magma/maple/mathematica/matlab/...) are
  intentionally not ported.
- `interfaces_maxima` needs an external `maxima` binary; only `maxima_lib`
  is available.

## Project layout (key paths)

- Sage source: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10` (meson build dir `build/cp312`)
- Port workspace: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port` (scripts, docs, patches, logs)
- Native libraries: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports` (gap-msvc, pari-gcc, tex-alt, ...)
- conda env: `D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev`
- External data: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data` (4d polytopes via POLYTOPE_DATA_DIR)

## Critical local patches (do not lose)

- `patch_editable_loader.py`: caches the meson install plan; without it
  `import sage.all` takes ~250 s instead of ~7 s.  Re-run after any
  editable-hook reinstall/reconfigure.
- factorization retries in `multi_polynomial_libsingular.pyx` and
  `sage/interfaces/singular.py`.
- NTL-consistent libSingular link: `libpolys_rebuild\libpolys_new.lib` +
  `kernel_rebuild\libkernel_new.lib`; use the full MSVC link.exe path.
- Do not restore `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\link.exe` (Cygwin tool
  shadowing the MSVC linker).
- Doctest runner must use file redirection, never subprocess PIPE.
- MiKTeX local patches: polyglossia `\g__xpg_unibidi_str`, french.ldf
  `\IfDocumentMetadataT` fallback; `hyph-utf8` installed.

## Verification commands

```bat
cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_verify.bat
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_doctest_baseline.py --include src/sage/misc --timeout 900
sage -t --serial src/sage/interfaces/gap.py
```

## Continuation rules

1. Activate with `env_sage_dev.bat`; put `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc` on PATH for GAP tests.
2. Run heavy Sage jobs serially (shared `~/.sage/cache` can race).
3. Every new document must be added in English and Chinese and listed in
   BILINGUAL_INDEX.md.
4. Update STATUS.md/HANDOFF.md when completing a task.


## Expected failures / expected lists

Some doctests and verification checks are expected to fail on this native
Windows port because they depend on POSIX features (permissions, /tmp,
ls/cc/gfortran), optional external tools, or pre-existing upstream
formatting/ordering differences. They are normalised instead of silently
ignored:

- doctest_baseline_expected.json lists expected doctest files with a reason;
  the baseline driver reports them as expected (not failures) and
  T18_REGRESSION_auto.md documents every reason.
- check_final.py has an internal expected list (currently interfaces_maxima:
  no external maxima binary); such checks print OK with expected=1 and do not
  fail the harness. Result: 31/31 checks pass, 1 expected.

When a listed failure is actually fixed, remove its entry from the expected
list so the improvement is enforced.

