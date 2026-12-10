# SageMath 10.10 native-Windows port - session handoff (English digest)

Chinese original (authoritative detailed log): [HANDOFF.md](HANDOFF.md).
Chinese/English note: HANDOFF.md keeps the full running history in Chinese;
this file is an English digest for bilingual access.

## 1. Goal and hard constraints
- Goal: complete native-Windows SageMath 10.10 build ("full" port), compiled
  locally on Windows.
- Hard constraint: no WSL / Cygwin / MSYS2 / MinGW toolchains; MSVC 19.29
  (VS2019 BuildTools) or clang-cl (MSVC ABI).
- Allowed: link prebuilt conda libraries (GMP/MPFR/NTL/FLINT/PARI...), use pip
  for pure-Python packages, download+unpack conda packages with
  `conda_fetch.py`; no mamba/conda installs.
- Machine: Win10, 4 GB RAM, builds/docs use -j1.

## 2. Key paths
- Sage source: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10` (meson-python editable build in `build/cp312`).
- conda env: `D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev`.
- Build script: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat` (log fullbuild.log).
- Status documents: `STATUS.md` (full history, sections 1-105), `VERIFICATION.md`.
- Port workspace: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port` (scripts, patches, docs, logs).
- Third-party sources/builds: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\{src,build,pkgs}`.
- Native tools: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\{gap-msvc,pari-gcc,tex-alt,graphviz,lrslib,pthreads}`.
- External data: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data` (POLYTOPE_DATA_DIR).

## 3. Build process
```bat
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat   REM vcvars64 + conda env + activate.d
cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat
cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\reconfigure.bat    REM after meson.build changes
```
- Pure Python edits need no rebuild (editable install).
- A new Python module needs its package meson.build `py.install_sources`.
- Important: re-run `python patch_editable_loader.py` after any editable-hook
  reinstall; otherwise `import sage.all` degrades from ~7 s to ~250 s.

## 4. Completed phases (P0-P2 + follow-ups)
- P0: `sage.all` namespace, 4ti2, nauty, python-igraph, pycosat,
  primecountpy, full databases (Cremona 614 MB, Jones, KnotInfo, Matroids,
  polytopes, graphs).
- P1: cddlib, meataxe, eclib, fplll/fpylll (all native MSVC).
- P2: Normaliz/pyNormaliz, threejs, tachyon, SAT solvers, lrs, PALP, TOPCOM,
  gfan 0.6.2, latte-integrale, msolve, tdlib, PPL/pplpy.
- Native Singular CLI (Singular.exe) linked from the port's static libs;
  pexpect interfaces fixed with a WindowsSpawn/ConPTY approach.
- Full HTML documentation (115 index pages, ~434 MB), offline MathJax,
  MiKTeX PDF toolchain (French PDFs now working, plot-enabled PDF verified).
- Windows doctest support: serial in-process forker, fd-level output capture,
  resumable baseline runner, machine-checkable verification scripts.
- GAP 4.16.1 native build (libgap.dll + gap.exe) with working `Exec`,
  parameter groups and pure-GAP package loading.

## 5. Recent highlights (STATUS 90-105)
- GAP doctests pass; T03/T28 complete; T33-T48 task board done; capability
  matrix 139 features / 105 present / 34 absent / 0 errors.
- T49: check_final rewritten (30/31 pass, only external maxima binary missing).
- T50: factorization root cause = inconsistent factory build archives plus
  nondeterministic factorization; bounded retries added in the Sage factor()
  and Singular interface; gap.py doctests now pass.
- T51: resumable doctest baseline: batch1 src/sage/misc 85 ok/17 fail,
  batch2 src/sage/structure complete, batch3 src/sage/rings running;
  failures are Windows/POSIX compatibility, optional tools, or pre-existing
  normalization differences.
- T52: MiKTeX hyph-utf8 + french.ldf fallback; French PDFs built;
  plot-enabled PDF verified; ja/zh blocked by missing pLaTeX/CJK engines.
- T53: GAP dynamic modules unsupported; pure GAP packages verified.
- T54: linbox/givaro/fflas no win-64 builds; native port out of scope.
- T55: lrslib ported from conda-forge win-64; feature now True.
- T56: no reproducible ECL abort; prior crashes were import-timeout artifacts.
- T57: ENVIRONMENT.md + run_verify.bat + patch inventory.
- T58+ board (current): finish doctest failures, full baseline, factory
  determinism, maxima, GAP dynamic modules, linbox/givaro/fflas, PDFs,
  optional libs, packaging, performance hardening, CI, and bilingual docs.

## 6. Critical pitfalls
- Do not restore `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\link.exe` (shadows MSVC linker).
- Do not run heavy Sage jobs in parallel (shared `~/.sage/cache` race).
- Doctest runner: file redirection only, never subprocess PIPE.
- libSingular rebuild must use `libpolys_rebuild`/`kernel_rebuild` archives and
  the full MSVC link.exe path.
- Keep local MiKTeX patches (polyglossia, french.ldf) after TeX package updates.

## 7. Verification
```bat
python port.py doctor
python port.py verify --quick
python check_final.py
python -u run_doctest_baseline.py --include src/sage/misc --timeout 900
cmd /c run_verify.bat
```
