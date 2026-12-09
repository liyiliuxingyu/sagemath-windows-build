## 138. T93: self-contained Windows wheel (pip install -> SageMath)

### Deliverable
- `sagemath-10.10-cp312-cp312-win_amd64.whl` (CPython 3.12, Windows x64),
  size ~1.59 GB, built from the existing native build tree and the
  `sage-dev` conda environment.
- `tools/wheel/build_mega_wheel.py` (builder) and `tools/wheel/test_wheel.py`
  (functional test).

### Contents
- staged Sage 10.10 tree (566 extension modules incl. the three manually
  built LinBox modules) + all Python dependency packages of the env;
- runtime DLLs (env root, `Library/bin`), `share/` data (Singular gftables,
  PARI data, ...), GAP 4.16.1 runtime subset (lib/grp/bin/gac/gap.ini +
  native libgap/gmp/zlib);
- `sage_runtime.pth` hook: sets SAGE_LOCAL/SAGE_SHARE/GAP_PREFIX/
  GAP_RUNTIME_BIN, registers DLL directories; `sage` console script.
- conda `*.dist-info` are relocated to `.data/purelib/` so pip accepts the
  single-dist-info wheel while `importlib.metadata` still works.

### Validation
Clean `python -m venv` (minimal PATH, no SAGE_* vars, no PYTHONPATH):
`pip install --no-deps` then `from sage.all import *` works. Verified:
factor(123456), factor(2^64+1), polynomial factorization, matrix(GF(7))
with flint class det/charpoly, sin(pi/3), SymmetricGroup(5).order()==120
(GAP), GF(2^8), sparse rational det/rank (LinBox), integral(x^2).

### Notes
- cp312 only; install unpacks to ~6-7 GB; GAP optional package collection
  (`pkg/`) is not bundled to keep the wheel below 2 GB.
- Report: `docs/T93_WHEEL.md` / `.zh-CN.md`.
