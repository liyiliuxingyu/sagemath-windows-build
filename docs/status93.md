## 93. T28 COMPLETE - upstream sage/all.py restored; task board 34/34 (2026-12-06, round 50)

### What was done
- Found `src/sage/all_original.py.bak`: the original upstream Sage 10.10
  `all.py` (13,162 bytes, with the upstream docstring, lazy imports,
  `clean_namespace()` and `finish_startup()`).
- Backed up the native-Windows curated version to `all_curated.py.bak`, then
  copied the upstream file back to `src/sage/all.py`.
- **No Windows-specific patches were needed**: the full upstream star-import
  chain now works because T02 (native libgap, GAP doctests passing), T05
  (Maxima/ECL), and the other port tasks are complete.

### Verification
    python -c "from sage.all import *"           -> SAGE_ALL_IMPORT_OK (RC=0)
    python port.py verify --quick                -> Sage 10.10, libhomfly True,
                                                    coxeter3 True, VERIFY_RC=0
    sage -c "from sage.all import *; print(ZZ(2)+2);
             print(SymmetricGroup(4).order()); print(len(dir()))"
                                                 -> 4 / 24 / 1895, RC=0
    sage -t src/sage/all.py                      -> All tests passed! [15 tests]

### Task board final state
- All 34 shared tasks (T01-T32 including sub-tasks) are marked **complete**.
- T02 (GAP Cython bindings) and T03 (permutation groups) completed in this
  and the previous rounds with all GAP-related doctests passing.
- Backups kept: `src/sage/all_curated.py.bak`, `src/sage/all_original.py.bak`.

### Remaining documented Windows-port limitations (not task failures)
- GAP `Exec()` / process spawning is disabled in the native GAP build (the
  corresponding doctest is tagged `# optional - gap_exec`).
- PARI/GP `gp.exe` cannot start on this machine (missing DLL entry point,
  0xC0000139); GAP/permutation group doctests pass regardless.
- Some optional spkg-based components remain unavailable (documented in
  CAPABILITY_MATRIX.md / STATUS).
