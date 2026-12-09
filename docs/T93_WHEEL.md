# T93 - Self-contained Windows wheel (pip install -> SageMath ready)

Date: 2026-12-09.

## Release

- GitHub release: https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-2026-12-09
- asset: `sagemath-10.10-cp312-cp312-win_amd64.whl` (1590 MiB)
- SHA-256: `75d309695826bf710cd9cf94d9676f832ce5bdc641309623e9ae055ba9e02814`

- Final validation (fresh venv, clean PATH): functional test all OK,
  `sage --version` -> `10.10`, `sage -c "print(factor(123456))"` ->
  `2^6 * 3 * 643`.

## Goal
Produce a `.whl` for the native Windows SageMath 10.10 build that can be
installed with `pip install sagemath-10.10-cp312-cp312-win_amd64.whl` into a
plain Python 3.12 environment and used directly (`from sage.all import *`,
matrices, groups, calculus, ...) without the original `D:\sn` trees.

## Build
1. `meson install -C build/cp312 --no-rebuild --skip-subprojects --destdir
   D:\sn\wheel-stage` stages the Sage install tree. The three manually built
   LinBox modules (`matrix_modn_dense_float`, `matrix_modn_dense_double`,
   `matrix_rational_sparse`) are copied into the stage because meson's own
   install data does not know about them.
2. `tools/wheel/build_mega_wheel.py` streams a wheel with:
   - the staged Sage package tree (566 extension modules, .py/.pyx sources),
   - all packages of the `sage-dev` conda environment's site-packages
     (dependencies such as numpy/scipy/sympy/cypari2/cysignals/gmpy2/...);
     conda `*.dist-info` directories are relocated to `.data/purelib/` so
     pip accepts a single-wheel layout while `importlib.metadata` still
     finds the versions (gmpy2 requires its metadata at import time),
   - runtime DLLs of the conda environment (root + `Library/bin`),
   - the environment `share/` tree (Singular gftables, PARI data, ...),
   - GAP 4.16.1 runtime subset: `lib`, `grp`, `bin`, `etc`, `gac`,
     `gap.ini`, `sysinfo.gap`, `gap.exe` plus the native
     `libgap.dll`/`libgmp-10.dll`/`zlib.dll` from `winports/gap-msvc`,
   - `sage_runtime.py` + `sage_runtime.pth` startup hook (sets
     SAGE_LOCAL/SAGE_SHARE/GAP_PREFIX/GAP_RUNTIME_BIN and registers the
     DLL directories before any Sage extension loads),
   - a `sage` console script (`sage.cli:main`).
3. Wheel tag: `cp312-cp312-win_amd64`; size **1590 MB**; ~65k files.

## Validation (clean venv, minimal PATH, no SAGE_* variables)
Created `python -m venv` from the build Python, set PATH to the Windows
system directories only, unset SAGE_LOCAL/SAGE_SHARE/PYTHONPATH, then:

    pip install --no-deps sagemath-10.10-cp312-cp312-win_amd64.whl

Result (all checks pass):
- `from sage.all import *` -> SageMath version 10.10;
- `factor(123456)` and `factor(2**64+1)`;
- polynomial factorization over QQ;
- `matrix(GF(7), ...)` -> Matrix_modn_dense_flint, det/charpoly;
- `sin(pi/3)` -> `1/2*sqrt(3)`;
- `SymmetricGroup(5).order()` -> 120 (GAP runtime works);
- `GF(2**8)`; sparse rational matrix determinant/rank (LinBox module);
- symbolic `integral` -> `1/3*x^3`.

## Usage

    py -3.12 -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install sagemath-10.10-cp312-cp312-win_amd64.whl
    C:\SageEnv\Scripts\python -c "from sage.all import *; print(factor(2024))"
    C:\SageEnv\Scripts\sage --version

## Limitations / notes
- Windows x64 + CPython 3.12 only (cp312 ABI).
- Wheel is ~1.6 GB; installation unpacks to ~6-7 GB and takes several
  minutes on a normal disk (many small files).
- The wheel bundles Python dependency packages, so it should be installed
  into a fresh venv (`--no-deps`); installing over an existing environment
  may overwrite package versions.
- GAP is included without the optional GAP package collection (`pkg/`) to
  keep the wheel below 2 GB; GAP core library/groups work.
- Optional databases/TeX interfaces are not bundled; platform limitations
  documented earlier (m4rie gf2e, cysignals.alarm) still apply.
- The conda `*.dist-info` relocation to `.data/purelib` is a packaging
  workaround; it is accepted by pip but is not a standard layout.

## Reproducibility

- `tools/wheel/build_mega_wheel.py` (build script, paths configurable),
- `tools/wheel/test_wheel.py` (functional test).
- Requires the staged install tree (`D:\sn\wheel-stage`) and the
  `sage-dev` environment of the native Windows port.
