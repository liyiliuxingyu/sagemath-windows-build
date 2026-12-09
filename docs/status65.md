## 65. T05 Maxima build: defsystem compile succeeds, fas loading fails (2026-12-06)

### Progress
- Instrumented Maxima's do-compile-ecl: defsystem now reaches the compiler,
  and compile-file of maxima-package.lisp SUCCEEDS (DCE-OK), producing
  src/binary-ecl/maxima-package.fasc (only 4.5 KB).
- Immediately afterwards ECL/defsystem fails while loading that compiled
  product: the error is masked by the console/debugger problem
  ("GetNumberOfConsoleInputEvents() failed"); loading the .fasc manually with
  "ecl --eval (load ...)" also exits with code 1 and no output.
- The .fasc extension (instead of a normal .fas) indicates that the
  :system-p compiler option still affects ECL's output (ECL 24 native compiled
  fasl format); loading it probably requires the companion .o/.c files that
  were not produced.

### Next options (for T05)
1. Bypass mk:oos and compile each Maxima source file with plain compile-file
   (verified working for maxima-package.lisp), then load the resulting fasls
   in maxima.system order.
2. Remove the "#+ecl :compiler-options (:system-p t)" entry from
   maxima.system so defsystem passes no compiler options at all.
3. Investigate ECL's compile-file output extension handling
   (:output-file ending in .fas -> .fasc).

### Other work this round
- GAP libgap investigation (T02 runtime blocker) from STATUS 64 stands:
  official GAP 4.16.1 Windows is MSYS2/Cygwin-based; loading libgap.dll into
  native Python spins during GAP initialization.  Next: gap.exe subprocess
  interface or native MSVC libgap build (from GAP source).

### Task board
- 28 of 34 completed.  Remaining: T02/T03 (GAP runtime), T05 (Maxima fas
  loading), T09, T28, T32.
