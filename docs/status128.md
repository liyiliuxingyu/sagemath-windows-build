## 128. T91 investigation round 1: libgap import crash localized

### Symptom
- Since ~17:24 local time, importing `sage.libs.gap` (and therefore
  `sage.all`, which imports the GAP interfaces lazily/eagerly in this port)
  crashes with 0xC0000005 and no Python traceback.
- Core CI (`check_final`, `verify_quick`) still passes because it does not
  import libgap.

### What was localized
- Audit-hook import trace shows the last import before the crash is
  `sage.libs.gap.saved_workspace`; the crash happens in
  `GAP_Initialize()` which `sage.libs.gap.util.initialize()` calls from the
  `libgap` module import.
- Sanity checks that still succeed:
  - `import cysignals`, `import sage.structure.element`,
    `import sage.rings.integer`, `import sage.libs.singular.function`,
    `import sage.rings.polynomial.polynomial_ring` all work;
  - `ctypes` loading of `util.pyd`, `element.pyd` and `libgap.dll` works;
  - the port's own MSVC `gap-msvc\gap.exe` initializes the same GAP library
    tree correctly;
  - the bare-Python script `smoke_native_libgap.py` (ctypes + GAP_Initialize
    with the same argv and Sage's gaprc) succeeds, even after importing Sage
    modules (structure, integer, singular, polynomial_ring) first.
- The crash is nondeterministic: a few runs (typically slower/verbose imports)
  succeeded, most crash; the crash rate increased to ~100%.

### Ruled out
- GAP DLL version (all libgap.dll copies are identical, and both the T77
  relinked DLL and the older .bak reproduce the crash);
- the Gauss package / gauss.so state; fresh DOT_SAGE; GAP memory size
  (SAGE_GAP_MEMORY 16m/64m/256m); sage.gaprc contents; package metadata
  scanning (orb/gauss PackageInfo.g removed); `libgmp-10.dll` sibling
  presence; single-threaded BLAS; GC disabled; Python malloc/dev mode.

### Next experiments (for the next round)
1. Rebuild libgap.dll from the T77 sources with
   `rebuild_libgap_api.bat` + the link scripts, then retest (backup of the
   current DLLs exists in the runtime tree).
2. Build a tiny Cython module that calls GAP_Initialize with the exact Sage
   callbacks (`gasman_callback`/`error_handler`) to separate callback vs
   DLL/library issues.
3. If still unresolved and reproducible after a clean reboot, treat it as an
   OS-level/runtime-environment issue and document the workaround.

### Impact
- T89 GAP package testing and T90 real portable-launcher verification are
  blocked by this crash; their non-GAP parts are already verified
  (bundle verification script PASS, core CI PASS).
