## 50. Task-board execution: T12a coxeter3 port (2026-12-05)

### Source
- The Sage mirror https://mirrors.mit.edu/sage/spkg/optional/coxeter3-1.1.spkg
  was downloaded (227 KB) and unpacked to
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\src.
- Note: Sage 10.10 expects a newer coxeter3 fork (namespace coxeter), while
  the mirror only carries the 1.1 release (namespaces coxgroup/type).  The
  Cython declaration file was adapted (coxeter::Type -> type::Type,
  coxeter::CoxGroup -> coxgroup::CoxGroup); basic APIs work, deeper APIs may
  differ.

### MSVC build
- Build tree D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\coxeter3: the spkg sources plus
  patches/sage.cpp and patches/sage.h.
- Necessary fixes:
  - files.h had the same default argument in two declarations of
    printHeckeElt -> MSVC error C2572; the duplicate declaration was removed;
  - MSVC does not accept the C++ alternative tokens (not/and/or/xor) as
    keywords -> msvc_compat_coxeter.h defines them, force-included with /FI;
  - compile line: cl /nologo /c /O2 /MD /DNDEBUG /DFAST /DALLTRUE /EHsc /W0
    /D_CRT_SECURE_NO_WARNINGS /FImsvc_compat_coxeter.h /I. *.cpp;
    then lib /OUT:coxeter3.lib *.obj (4.3 MB static library).
- Installed prefix D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\coxeter3:
  include/coxeter/*.h(pp) (headers included as "coxeter/..."),
  lib/coxeter3.lib, and the runtime data directories
  (coxeter_matrices, headers, messages) with directories.h patched to that
  absolute path.
- src/sage/libs/coxeter3/meson.build: on Windows the coxeter3 dependency is a
  declare_dependency with the include dir and coxeter3.lib.

### Verification
- Coxeter3().is_present() -> True;
- from sage.libs.coxeter3.coxeter import String, Type: String("hello") has
  hash equal to hash("hello"), len 5; Type("A") works;
- CoxGroup(['A', 5]) -> "Coxeter group of type A and rank 5", rank() = 5,
  order() = 720;
- high-level sage.combinat.root_system.coxeter_group.CoxeterGroup(['A', 3],
  implementation='coxeter3') constructs
  "Coxeter group of type ['A', 3] implemented by Coxeter3" (the high-level
  class does not expose order(); constructing works).
- The coxeter3 feature is now part of the port; doctests gated with
  "# needs coxeter3" can run.

### T20 / task board
- T20 PDF driver was paused for the build and restarted afterwards.
- Completed: T06, T07, T10, T11, T12a, T12b, T16, T17, T20, T22, T23, T24,
  T27, T29, T30, T31 (16 of 34).
- Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T08, T12c, T12d,
  T13-T15, T18, T21, T25/T26, T28, T32.
