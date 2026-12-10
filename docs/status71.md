## 71. T32 capability matrix - DONE (2026-12-06)

### Deliverable
- CAPABILITY_MATRIX.md: Sage 10.10 native-Windows capability snapshot.
  - 139 sage.features entries: 91 present, 46 absent, 1 probe error.
  - Optional component status: ECL working; Maxima/maxima_lib working (T05);
    GAP/libgap blocked (official Windows build depends on cygwin1.dll; T02/T03);
    ConPTY backend available (T09); PDF documentation partial (3 manuals built,
    driver inventory issue remains).
  - Doctest snapshot from T18 (4232 tests / 64 failures, failure classes).
  - Task board snapshot and known blockers.
- capability_matrix.json (raw data) + build_capability.py / format_capability.py
  (regeneration scripts).  NOTE: pkgutil-based all_features() returns nothing
  under the meson editable install, so build_capability.py enumerates the
  feature modules directly from src/sage/features/*.py.

### Task board
- T32 completed (dependencies cleared: the matrix is delivered as a current
  capability snapshot with the remaining blockers explicitly documented;
  it can be regenerated as work progresses).
- Completed: 31 of 34.  Open: T02/T03 (GAP runtime, blocked by the
  MSYS2/Cygwin ABI of the official GAP Windows build), T28 (depends on T02).

### Next
- Final report / cleanup: keep T02/T03 documented as blocked with the
  evidence gathered (libgap.dll depends on cygwin1.dll, GAP_Initialize spins
  in a native Python process; artifacts backed up in
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd).
