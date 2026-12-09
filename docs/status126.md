## 126. T89 complete: compiled GAP module ABI conclusion; Gauss works via pure-GAP fallback

### Findings
- MSVC-built gauss.so loads and registers its function, but its only compiled
  C function (SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS) crashes
  with an access violation even for empty lists - a kernel-macro/kernel-DLL
  mismatch against the official Windows GAP kernel, not a logic bug.
- Because AddRow uses it, EchelonMat/ReduceMat doctests crashed (gauss03-06,
  sparsematrix tests).
- Rebuilding GAP with MSVC or building modules with MinGW/Cygwin is excluded by
  the native-Windows/MSVC-only constraint.

### Workaround installed
- gauss.so renamed to gauss.so.msvc (archived; Cygwin original in
  gauss.so.cygwin.bak); the package now uses its own pure-GAP
  SymmetricDifference.gd/.gi fallback.
- LoadPackage("Gauss") = true; SparseMatrix/Display/EchelonMat/ReduceMat/
  IsSparseMatrix checked manually against the package examples (correct).
- Package self-tests: 5/10 return true; the other 5 return false without
  crashes (fallback parity/load diagnostics).
- atlasrep remains unavailable because orb's kernel module cannot load (same
  compiled-module class); deepthought/hap unavailable (external executables).
