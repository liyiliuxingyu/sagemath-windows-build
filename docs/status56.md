## 56. Task-board execution: T13 lcalc port and optional-lib conclusions (2026-12-06)

### lcalc_Lfunction - DONE
- libLfunction 2.1.0 (from the Sage mirror upstream/lcalc tarball) built with
  MSVC from its 7 .cc files; a hand-written config.h was used, with
  -DPRECISION_DOUBLE (the "double" precision default of lcalc's configure).
- Static library lcalc.lib (2.6 MB) installed in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\lcalc with
  headers under include/lcalc/ (so that Sage's lcalc_sage.h, which includes
  "lcalc/L.h", resolves).
- src/sage/libs/lcalc/meson.build got a Windows declare_dependency with
  compile args -I <prefix>/include, -DPRECISION_DOUBLE and
  -D__restrict__=__restrict (MSVC does not accept __restrict__), and link
  args lcalc.lib + mpfr.lib + gmp.lib.
- Result: lcalc_Lfunction.cp312-win_amd64.pyd (945 KB) built; verification
  Lfunction_from_character(DirichletGroup(5)[1]).value(0.5) =
  0.763747880117187 + 0.216964767518833*I, value(0.2+0.4*I) also computed,
  exit 0.

### Other optional-library conclusions (closed in T13)
- libbraiding 1.3.2: done earlier (STATUS 53), braiding.pyd importable.
- linbox / fflas-ffpack / givaro: no Windows binaries are available and a
  source port would require porting the whole template stack; recorded as
  not ported (the six matrix variant modules stay absent; this was already
  the T11 conclusion).
- sirocco's MPFR path (contpath_mp) still crashes (documented in STATUS 53);
  the double path works.
- rankwidth: no source available.

### T20 / task board
- T20 PDF driver paused for the lcalc build and restarted afterwards.
- Completed: T06, T07, T10, T11, T12a-d, T13, T16, T17, T20, T21, T22, T23,
  T24, T25, T26, T27, T29, T30, T31 (22 of 34).
- Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T08, T14, T15, T18,
  T28, T32.
