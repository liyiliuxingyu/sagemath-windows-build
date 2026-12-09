## 68. Maxima/ECL build breakthrough: 24 files compiled (2026-12-06)

### Key discovery
- The conda ECL does NOT produce a normal ".fas" for
  (compile-file file :output-file "x.fas"); it produces "x.fasc".
  The .fasc produced by the DEFAULT compile-file call loads fine (verified
  with a trivial hello file and with an explicit :output-file "x.fasc"), while
  loading the explicit ".fas" product failed earlier with Windows error 0.
- So the Maxima build patches are now:
  - lisp-utils/defsystem.lisp: ECL binary extension "fas" -> "fasc".
  - src/maxima.system: do-compile-ecl writes .fasc and calls (load file)
    before compile-file, so helper functions used by macros in the same file
    are available at compile time.
- Result: defsystem compiled AND loaded 24 Maxima files successfully
  (maxima-package, clmacs, ecl-port, command-line, mopers, ... all DCE-OK).
  This is by far the deepest point reached in the Maxima build.

### Current failure
- Compiling src/mforma.lisp fails with:
    LET: The variable MAXIMA::|:-FLAG| occurs more than once in the LET.
  (a macro expands to a LET with a duplicated ": -FLAG"-like variable; likely
  an ECL 24.5 vs Maxima 5.49 compatibility issue, possibly affected by the
  load-before-compile step).
- Next: inspect mforma.lisp (mformat-loop-c / :-flag), try compiling it
  without the pre-load, patch the expansion, or adjust the compile strategy.
  24/200+ files compiled, 13 .fasc artifacts present.

### Also
- T20 PDF driver restarted with the fixed skip-failure logic.

### Task board
- 29 of 34 completed. Remaining: T02/T03 (GAP runtime), T05 (Maxima build in
  progress), T28, T32 (depend on the above).
