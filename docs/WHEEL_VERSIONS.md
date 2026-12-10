# Wheel availability per Python version (3.7 - 3.15)

Requested: build wheels for CPython 3.7 through 3.15. This is not possible
for most of those versions; the table below explains exactly why.

| Python | Status | Reason |
|---|---|---|
| 3.7, 3.8 | impossible | SageMath 10.10 requires Python >= 3.12 (`pyproject.toml: requires-python = ">=3.12, <3.15"`). Those Pythons are end-of-life and cannot run the Sage 10.10 code. |
| 3.9, 3.10, 3.11 | impossible | Same upstream minimum (>= 3.12). A wheel cannot be produced without porting Sage backwards; rename-tagged wheels would fail at import (cp312 extension ABI). |
| 3.12 | **available** | Official support range; this native Windows port is built for CPython 3.12 (cp312). Wheel: `sagemath-10.10-cp312-cp312-win_amd64.whl`. |
| 3.13 | **available** | Built with CPython 3.13.17: 566 Sage extension modules + per-ABI dependencies (numpy/scipy/gmpy2/cysignals/memory_allocator from Windows wheels, cypari2 built from source); wheel `sagemath-10.10-cp313-cp313-win_amd64.whl` (1649.9 MB), validated in a clean venv. |
| 3.14 | **available** | Built with CPython 3.14.11: same dependency/build procedure as 3.13; wheel `sagemath-10.10-cp314-cp314-win_amd64.whl` (1618.6 MB), validated in a clean venv. |
| 3.15 | not supported | SageMath 10.10 metadata excludes 3.15 (`<3.15`); no compatible dependency set. |

## Why a cp312 wheel cannot be relabelled

Windows extension modules (`.pyd`) contain the CPython ABI tag; the wheel
filename and `WHEEL` metadata must match the interpreter
(`cp312-cp312-win_amd64`). Installing such a wheel into Python 3.13 would
either be rejected by pip or fail to load the compiled modules.

## What is available now

- GitHub release **wheel-multiabi-2026-12-10**:
  `sagemath-10.10-cp312-cp312-win_amd64.whl` (CPython 3.12),
  `sagemath-10.10-cp313-cp313-win_amd64.whl` (CPython 3.13),
  `sagemath-10.10-cp314-cp314-win_amd64.whl` (CPython 3.14);
  each is self-contained (Python dependencies, runtime DLLs, share data,
  full GAP runtime including the optional package collection).
- Validation: clean venv, minimal PATH, `pip install --no-deps`, then
  `from sage.all import *`, factorization, matrices, groups, GAP packages,
  PARI, numpy/scipy - all passed for 3.12, 3.13 and 3.14.
- **Full variants** (including the Cremona database and all bundled dependency/\n  build packages) are published as split 7z archives: `sagemath-10.10-cp312-full.7z.001/.002`, `...cp313-full...`, `...cp314-full...`; extract with 7-Zip and pip-install the contained .whl. Validated for cp313/cp314 including the Cremona database.\n- Linux/macOS users: use the official SageMath downloads or conda packages.
