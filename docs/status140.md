## 140. T94: multi-ABI (3.12/3.13/3.14) wheels - started

### Toolchains
- CPython 3.13.17 -> `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\py313`; CPython 3.14.11 -> `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\py314`
  (official installers, headers/libs + pip present).
- venvs: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\venv313`, `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\venv314`.

### Dependencies (both new ABIs)
- numpy 2.5.5, scipy 1.18.1, gmpy2 2.3.2, cysignals 1.13.1,
  memory_allocator 0.2.1, conway-polynomials, primecountpy, cython,
  meson, meson-python, pkgconfig, sympy/mpmath/networkx/ipython etc.
- cypari2 2.2.9 built from patched sdist for cp313 and cp314 against the
  existing conda PARI 2.17.3; patches: MSVC `-v` checks removed,
  `pari_datadir=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\pari-share` (pari.desc + data dirs).
- fpylll/pplpy unavailable on Windows for these ABIs; verified sage.all
  imports without them.

### Sage build
- `meson setup build/cp313` and `build/cp314` succeeded (516 targets).
- fixes: conda `pthread_compat.h` pid_t conflict with CPython 3.13/3.14
  pyconfig.h (SAGE_PID_T_INT switch + c_args/cpp_args),
  `-Db_ndebug=if-release` required (bliss asserts otherwise).
- cp313 compile running (740+/1270 targets, no errors at last check);
  cp314 configured and queued.

### Task board
- T100 (Python toolchains) complete; T101 (deps) complete;
- T102 (Sage modules) in progress; T103/T104 pending.
