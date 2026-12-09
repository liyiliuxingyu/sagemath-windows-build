## 69. Maxima defsystem build COMPLETED on native Windows (2026-12-06)

### Result
- "maxima" defsystem finished: output "- Providing system maxima",
  MAXIMA_BUILD=0, and **181 .fasc files** are in
  src/maxima-5.49.0/src/binary-ecl, all compiled and loaded by ECL.
  This is a complete bytecode Maxima build with the conda ECL.

### Local patches that made it possible
1. lisp-utils/defsystem.lisp: ECL binary extension "fas" -> "fasc".
2. src/maxima.system: do-compile-ecl writes .fasc; loads the source before
   compile-file ONLY for defmfun-check.lisp (general pre-loading duplicates
   macro state in mforma.lisp).
3. Removed corrupt/truncated .fasc files left after failed compiles
   (rat3a, specfn) and re-ran.
4. src/ecl-port.lisp: removed ffi::c-inline (not available in bytecode
   builds) and disabled the floating-point-overflow trap (specfn.lisp constant
   folding overflows at compile time).
5. src/server.lisp: disable the ext:+SIGPIPE+ handler on Windows.
6. src/limit.lisp: replaced the two #$...$ literals with
   (div '$%pi 2) / (mul -1 (div '$%pi 2)).

### Next steps for T05
- Build a MAXIMA_FAS loader: a small file that loads defsystem, registers the
  maxima source dir and runs (mk:oos "maxima" :load), then (provide 'maxima);
  set MAXIMA_FAS/MAXIMA_PREFIX and create <prefix>/share/maxima/<version>
  layout (junction to the source share tree); then test
  sage.interfaces.maxima_lib (it does "(require 'maxima MAXIMA_FAS)" followed
  by (set-locale-subdir), (set-pathnames), (initialize-runtime-globals)).
- If maxima_lib works, T05 acceptance is met and T28/T32 may become feasible.

### Task board
- 29 of 34 completed. Remaining: T02/T03 (GAP runtime), T05 (Maxima -
  build done, runtime loading next), T28, T32.
