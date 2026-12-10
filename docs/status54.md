## 54. Coxeter3 upgraded to the exact Sage 10.10 version (2026-12-06)

- Sources: the Sage mirror has the tarball at
  https://mirrors.mit.edu/sage/spkg/upstream/coxeter3/coxeter-8ac9c717...tar.bz2
  (note: the directory is "coxeter3", not "coxeter"); 205876 bytes,
  downloaded and unpacked to D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\src2.
- The new source uses namespace coxeter, so src/sage/libs/coxeter3/decl.pxd
  was restored to its upstream form (coxeter::Type, coxeter::CoxGroup); the
  1.1-era type::/coxgroup:: adaptation is no longer needed.
- Sage-specific patches applied by hand:
  - sage.cpp/sage.h extracted from build/pkgs/coxeter3/patches/sage.patch;
  - files.h duplicate printHeckeElt declaration removed (files.h.patch);
  - directories.h paths replaced by the absolute
    D:/sn/winports/coxeter3/coxeter/... data locations;
  - MSVC alternative tokens (not/and/or/xor) handled via
    msvc_compat_coxeter.h force-included with /FI.
- Build: cl /c /O2 /MD /DNDEBUG /DFAST /DALLTRUE /EHsc /I. *.cpp, then
  lib /OUT:coxeter3.lib (4.3 MB; compiled cleanly on the first try, the old
  1.1 source had needed more fixes).  Headers and lib installed into
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports/coxeter3; the module rebuilt
  (coxeter.cp312-win_amd64.pyd, 407 KB) with the existing meson Windows
  declare_dependency branch unchanged.
- Verification: Coxeter3().is_present() True; String/Type work;
  CoxGroup(['A', 5]) rank 5, order 720; high-level
  CoxeterGroup(['A', 3], implementation='coxeter3') constructs and its
  coxeter_matrix() is [[1,3,2],[3,1,3],[2,3,1]]; exit code 0.
- Consequence: the coxeter3 feature now corresponds to the exact version
  Sage 10.10 expects, removing the 1.1 version mismatch documented in
  STATUS 50.

### T20
- The PDF driver was paused for the rebuild and restarted afterwards.
- Completed: 20 of 34 tasks (see STATUS 53 for the list); T12a now upgraded.
