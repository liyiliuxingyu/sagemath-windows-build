## 70. T05 maxima_lib working on native Windows - DONE (2026-12-06)

### Result
- Maxima 5.49.0 was fully compiled with the conda ECL (see STATUS 69) and
  the runtime is now wired up:
  - D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\maxima_loader.lisp is used as MAXIMA_FAS: it loads
    defsystem, loads the maxima system, installs a placeholder
    sb-bsd-sockets package (server.lisp requires it for #+(or ecl sbcl)),
    provides the maxima system and installs the Macsyma readtable.
  - activate.d sets MAXIMA_PREFIX (source tree), MAXIMA_FAS, MAXIMA_USERDIR
    and MAXIMA_LAYOUT_AUTOTOOLS=false.
  - sage/interfaces/maxima_lib.py has a win32 patch: after
    (in-package :maxima) it calls (set-readtable-for-macsyma); the bytecode
    Maxima load does not install the #$...$ reader by itself.
- Evidence: test_maxima_lib.log
    maxima(1+1)            -> 2
    maxima("factor(x^2-1)")-> (x - 1) (x + 1)
    MAXIMA_T05_OK
  So sage.libs.ecl imports and maxima_lib works (T05 acceptance).

### Notes
- In this port maxima_lib must be imported after "import sage.all".
- T04's maxima path can now use the library interface as well.
- Documents: T05_MAXIMA_LIB.md.

### Task board
- 30 of 34 completed. Remaining: T02/T03 (GAP runtime), T28 (needs T02),
  T32 (capability matrix, blocked by the remaining tasks).
