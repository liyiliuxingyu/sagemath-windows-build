# Wheel availability per Python version (3.7 - 3.15)

Requested: build wheels for CPython 3.7 through 3.15. This is not possible
for most of those versions; the table below explains exactly why.

| Python | Status | Reason |
|---|---|---|
| 3.7, 3.8 | impossible | SageMath 10.10 requires Python >= 3.12 (`pyproject.toml: requires-python = ">=3.12, <3.15"`). Those Pythons are end-of-life and cannot run the Sage 10.10 code. |
| 3.9, 3.10, 3.11 | impossible | Same upstream minimum (>= 3.12). A wheel cannot be produced without porting Sage backwards; rename-tagged wheels would fail at import (cp312 extension ABI). |
| 3.12 | **available** | Official support range; this native Windows port is built for CPython 3.12 (cp312). Wheel: `sagemath-10.10-cp312-cp312-win_amd64.whl`. |
| 3.13 | possible only after a full rebuild | Upstream Sage 10.10 supports < 3.15, but a cp312 wheel cannot be reused. A cp313 wheel requires CPython 3.13 x64 **and** rebuilding all 566 Sage extension modules plus every binary dependency (numpy, scipy, cypari2, cysignals, gmpy2, memory_allocator, pplpy, fpylll, ...) for cp313. Most of these have no Windows cp313 wheels, so they must be compiled against the Windows libraries (GMP/MPFR/FLINT/NTL/PARI/Singular...). Estimate: multi-week project, not done. |
| 3.14 | possible only after a full rebuild | Same as 3.13 (upstream range includes 3.14, but no cp314 builds exist for this port or for most binary dependencies on Windows). |
| 3.15 | not supported | SageMath 10.10 metadata excludes 3.15 (`<3.15`); no compatible dependency set. |

## Why a cp312 wheel cannot be relabelled

Windows extension modules (`.pyd`) contain the CPython ABI tag; the wheel
filename and `WHEEL` metadata must match the interpreter
(`cp312-cp312-win_amd64`). Installing such a wheel into Python 3.13 would
either be rejected by pip or fail to load the compiled modules.

## What is available now

- CPython 3.12 / Windows x64: self-contained wheel (SageMath 10.10, full
  GAP runtime including the optional package collection), validated with
  `pip install` in a clean venv.
- Linux/macOS users: use the official SageMath downloads or conda packages.
- If wheels for 3.13/3.14 on Windows are required, they must be built from
  source in a dedicated multi-week effort (native toolchain, per-version
  dependency rebuilds); this repository's scripts are the starting point.
