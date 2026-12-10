## 53. Task-board execution: T12d mcqd/sirocco, libbraiding build (2026-12-05)

### Sources (Sage upstream mirror)
- https://mirrors.mit.edu/sage/spkg/upstream/ has per-package directories.
  Note: the coxeter3 directory is called "coxeter3" (not "coxeter"); the
  correct Sage 10.10 tarball is
  coxeter3/coxeter-8ac9c71723c8ca57a836d6381aed125261e44e9e.tar.bz2 and was
  downloaded successfully (205876 bytes).
- libbraiding-1.3.2-actually-1.3.2.tar.gz, libsirocco-2.1.1.tar.gz and
  mcqd-1.0.tar.bz2 from the mirror upstream dirs.

### mcqd - DONE
- Header-only library: mcqd.h installed into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\mcqd\include
  (and the environment include dir); sage/graphs/meson.build got a Windows
  declare_dependency with that include dir.
- Built sage/graphs/mcqd.pyd; verification:
  Mcqd().is_present() -> True; mcqd(G) returns the maximum clique
  ([2,1,0] on a triangle, [3,2] on a path with 4 vertices).

### libbraiding - DONE (used by sage.libs.braiding)
- lib/braiding.cpp and lib/cbraid.cpp compiled with cl into braiding.lib
  (2.3 MB), headers and lib installed in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\braiding, meson
  libs/meson.build got a Windows declare_dependency.
- Built sage/libs/braiding.pyd (243 KB); module imports and exposes
  centralizer, conjugatingbraid, leftnormalform, rightnormalform, rigidity,
  thurston_type, etc.  (The high-level BraidGroup still depends on GAP, so
  the doctests using BraidGroup remain blocked.)

### sirocco - DONE with one known limitation
- libsirocco 2.1.1: 7 .cpp files compiled with cl into sirocco.lib (1.1 MB).
  MSVC port changes: variable-length arrays in polynomial.hpp (9) and
  sirocco.cpp (16) replaced by std::vector, and the vector arguments passed
  to functions expecting T* were switched to .data() (15 places).
  Installed prefix D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sirocco (include/ + lib/sirocco.lib),
  meson libs/meson.build got a Windows declare_dependency that also links
  mpfr.lib and gmp.lib.
- Built sage/libs/sirocco.pyd (190 KB); Sirocco().is_present() -> True;
  contpath(2, pol, RR(0), RR(0)) returns the expected four roots
  (0,0,0), (0.3535533905932738, -0.125, 0), ... .
- Known limitation: contpath_mp (the MPFR arithmetic path) crashes the
  process with 0xC0000374 (heap corruption).  The double-precision path
  works, so the module is usable but the MP version needs further debugging
  (suspected MPFR ABI interaction with the custom std::vector patch).

### rankwidth
- No upstream source directory on the mirror and no conda/pip source was
  found; recorded as not portable for now.

### T20 and task board
- The T20 PDF driver was paused during the builds and restarted afterwards.
- Completed: T06, T07, T10, T11, T12a, T12b, T12c, T12d, T16, T17, T20, T21,
  T22, T23, T24, T26, T27, T29, T30, T31 (20 of 34).
- Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T08, T13-T15, T18,
  T25, T28, T32.
