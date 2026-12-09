
## Update 2026-12-07 (task board T33+ complete)

- T33 PARI/GP interface fixed (isolated GCC PARI runtime + ConPTYSpawn).
- T34 sage.features enumeration fixed; capability matrix regenerated
  (139 features / 103 present / 34 absent).
- T35 doctest regression fixed (misc/rings batch: cachefunc 856, functional
  426, rational 581, integer_ring 227 tests all pass; several Windows bugs
  fixed: cython output, FileCache paths, use_fork fallback, cypari2 error
  propagation, NumPy2 int64 interfaces).
- T36 native GAP Process/Exec implemented (CreateProcessA + GAP PATH parsing
  + fd-level doctest capture); element/util/libgap GAP doctests all pass.
- T37 no Cygwin/msys dependency in any of the 563 built extension modules.
- T38 GAP lifecycle scenarios rc=0, pexpect quit/restart OK.
- T39-T42 module/component strategy documented; padic_relaxed_element built;
  matrix_cyclo_dense decoupled from linbox path so sage.modular works.
- T43 capability matrix regenerated.
- T44 documentation: 25 book-level PDF manuals built, offline MathJax
  (1401 local refs, 0 CDN), docbuild CLI works.
- T45 sage CLI compatibility commands verified.
- T46 final verification: port.py verify --quick/--full RC=0, version 10.10,
  smoke tests, GAP and GP doctests pass.
- T47 optional libraries: lrcalc and cvxopt installed via pip and their
  features now present; remaining absences are external programs/heavy C
  libraries/data packages (documented in CAPABILITY_MATRIX.md).
- T48 documented limitation: libSingular/factory multivariate high-degree
  factorisation returns input for some reducible polynomials (gap.py
  docstring doctests affected); native factory algorithm issue, out of scope.

Known Windows-port limitations are collected in CAPABILITY_MATRIX.md and
STATUS.md sections 83-98.
