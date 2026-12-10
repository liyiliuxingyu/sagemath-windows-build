## 42. Task-board execution: T06, T07, T10 (2026-12-05)

### T06 sage_ostools pure-Python fallback - DONE
- sage/misc/sage_ostools.pyx uses POSIX dup/dup2 (posix.unistd cimport) and is
  skipped on Windows; a pure-Python fallback
  src/sage/misc/sage_ostools.py now provides have_program(), restore_cwd()
  and redirection (including close semantics and "source already redirected"
  checks) using os.dup/os.dup2.
- sage/misc/meson.build installs the .py file on all platforms (extension
  module still wins where it is built).
- Verified (activated sage-dev env): imports, restore_cwd, redirection
  (single and reusable with close=False), and sage.misc.cython imports OK.
  Evidence: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_t06.py, t06_t07_tests.log.

### T07 process fallback - DONE
- sage/interfaces/process.pyx is POSIX-only (fork/pselect) and skipped on
  Windows; a pure-Python fallback src/sage/interfaces/process.py now provides
  the terminate() context manager (close pipes, wait interval, send signals,
  last-resort kill) and a no-op ContainChildren.
- sage.interfaces.process was removed from the legacy stub list in
  src/sage/all.py.
- sage/geometry/polyhedron/palp_database.py reverted to the upstream import
  "from sage.interfaces.process import terminate" (the local win32
  terminate workaround is gone).
- Verified: terminate() kills a sleeping child in 0.2s, ContainChildren is a
  no-op, PALPreader(2) returns 16 polygons and Reflexive4dHodge(1,101) still
  works. Evidence: test_t07.py, test_palp2.log.

### T10 unbuilt Cython module classification - DONE
- unbuilt_modules_classified.md lists all 35 .pyx files without a compiled
  extension, with the dependency evidence (imports), whether the module is
  declared in its directory meson.build, and the planned action.
- Distribution of planned actions:
  - GAP related (T02/T03): 13 modules (libgap wrapper, permgroup element,
    matrix_gap, reflection groups, codecan, enumeration_mod_permgroup, ...)
  - ECL/Maxima (T05): 1 module (sage/libs/ecl.pyx)
  - POSIX fallbacks: 3 modules (sage_ostools T06 done, process T07 done,
    sagespawn T08 pending)
  - Standard module build gaps (T11): 6 modules (matrix_cyclo_dense,
    matrix_modn_dense_float/double, matrix_rational_sparse,
    padic_relaxed_element, polynomial_zz_pex)
  - Optional libraries (T12a-d): 8 modules (coxeter3, braiding, homfly,
    lcalc, libecm, sirocco, mcqd, rankwidth)
  - Other optional/Givaro/pbori/libpalp (T13): 4 modules

### Workflow note: adding a pure-Python fallback for a Cython module
1. Add the .py file to the directory's meson.build install_sources list.
2. Run meson setup --reconfigure build/cp312 (see D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\reconfigure.bat)
   and then meson compile -C build/cp312 -j 1.
3. The meson-python editable finder reads
   build/cp312/meson-info/intro-install_plan.json, so the new .py file becomes
   importable from the source tree after the reconfigure.
4. Remove the module name from the stub list in src/sage/all.py if present.
Reconfigure currently regenerates all 1666 targets (~5-8 minutes on this machine).
