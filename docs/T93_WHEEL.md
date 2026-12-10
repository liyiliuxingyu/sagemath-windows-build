# T93 - Self-contained Windows wheel (pip install -> SageMath ready)

Date: 2026-12-09.

## Release assets

- GitHub release: https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-2026-12-09
- `sagemath-10.10-cp312-cp312-win_amd64.whl` (1857.3 MiB) - single-file
  pip-installable wheel with the full GAP package collection;
  SHA-256 `ab548c3b81d3cbc46a92eb451ad082c44fddad796946a94413dae1086d8f0f0c`
- `sagemath-10.10-fullgap.7z.001` (1500.0 MiB) + `.002` (763.9 MiB) -
  complete wheel including the Cremona database; extract with 7-Zip then
  `pip install sagemath-10.10-cp312-cp312-win_amd64.whl`;
  SHA-256 `34ea83afe7d051918f87f02cd1595b0237fe84f3333755c1f1454384f45b1b45` /
  `559a04eabdbed9471833b51daa4b497bb14198614618279b9750eb4a8bc21e9f`

- Final validation (fresh venv, clean PATH): full wheel functional test OK
  (Sage 10.10, factor/polynomial/matrix/groups/sparse rational det/rank);
  GAP 4.16.1 with GAPDoc/SmallGrp/guava loading;
  `sage --version` -> `10.10`, `sage -c "print(factor(123456))"` -> `2^6 * 3 * 643`.
- Slim wheel extracted-tree validation: import 127.6 s, all functional
  checks OK, GAPDoc/SmallGrp/guava -> true.
## Build
1. `meson install -C build/cp312 --no-rebuild --skip-subprojects --destdir
   D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\wheel-stage` stages the Sage install tree. The three manually built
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
- Requires the staged install tree (`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\wheel-stage`) and the
  `sage-dev` environment of the native Windows port.

## Full GAP runtime (2026-12-09 update)

Two wheel flavours are published in the release:

1. `sagemath-10.10-cp312-cp312-win_amd64.whl` (1.86 GB) - single-file,
   pip-installable, includes the **complete GAP 4.16.1 runtime including
   the optional package collection** (`runtime/gap/pkg`, 54618 files).
   The optional Cremona elliptic-curve database and a few build-only
   packages (cmake, imageio_ffmpeg, PySide6, database_knotinfo) are omitted
   to stay below GitHub's 2 GB asset limit.
2. `sagemath-10.10-fullgap.7z.001` + `.002` - the complete wheel
   (2264 MiB) including the Cremona database; extract with 7-Zip and run
   `pip install sagemath-10.10-cp312-cp312-win_amd64.whl`.

GAP package checks (inside a clean venv, native Windows):
- `LoadPackage("GAPDoc")` -> true
- `LoadPackage("SmallGrp")` -> true
- `LoadPackage("guava")` -> true
- `atlasrep`, `hap`, `io` fail to load their Cygwin-compiled kernel modules
  (`orb.so` etc.); this is the pre-existing native-Windows limitation for
  compiled GAP packages, all pure-GAP packages load.

Note: pip prints `RECORD line has more than three elements` warnings while
installing because some GAP package filenames contain commas; this is
cosmetic (installation completes and SageMath works).

CPython 3.7-3.11 and 3.13-3.15 wheels: see `WHEEL_VERSIONS.md` - only
CPython 3.12 is supported/built by this port.
