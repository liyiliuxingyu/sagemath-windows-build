## 46. Task-board execution: T11 conclusion, T20 restart (2026-12-05)

### Important environment fix: MESONPY_EDITABLE_SKIP
- During the T20 PDF run the Sage import got stuck in the meson-python
  editable finder: its path hook calls _rebuild(), which spawns
  "meson compile" even though the build tree is complete.  On this 4 GB
  machine that child stalled and blocked the import for >30 minutes.
- env\etc\conda\activate.d\zz_offline_tools.bat now exports
  MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312, which makes the
  patched editable loader serve build/cp312/meson-info/intro-install_plan.json
  directly and never auto-rebuild.  Rebuilds are done explicitly with
  run_fullbuild.bat / reconfigure.bat.
- Verified: python -c "import sage" under the activated env completes without
  spawning a meson child (test_skip_env.bat: IMPORT_EXIT=0).

### T11 matrix module decision - DONE (work folded into T13)
- A FLINT-only dependency branch was added for matrix_cyclo_dense in
  src/sage/matrix/meson.build and the module was built successfully
  (matrix_cyclo_dense.cp312-win_amd64.pyd, 260 KB).
- However importing it fails: sage.matrix.misc cimports
  sage.matrix.matrix_rational_sparse, which needs linbox/givaro.  So the
  transitive dependency chain still requires the linbox/fflas-ffpack/givaro
  stack.
- Conclusion for all six T11 modules:
  - matrix_modn_dense_float / matrix_modn_dense_double: cimport linbox/givaro
    (the built matrix_modn_dense_flint is the available alternative);
  - matrix_rational_sparse: cimport linbox/givaro;
  - polynomial_zz_pex: needs givaro (already skipped in meson.build);
  - matrix_cyclo_dense: FLINT-only build works, but its import chain needs
    matrix_rational_sparse (linbox);
  - padic_relaxed_element: MSVC compile error C2143, skipped in meson.build.
- Therefore the remaining work is the linbox/fflas-ffpack/givaro port, which
  is now part of T13 ("范围补充" in the task description).  T11 is closed as
  a decision/verification task.

### T20 full PDF build restarted
- t20_pdf_all.py now uses CHUNK = 1 (one manual per process) for better
  resumability and lower peak memory.
- Restarted in background; first target set is the remaining main docs, then
  the 81 reference manuals.  Logs: docs_build/pdf_all.log and
  docs_build/t20_driver.log.

### Task board status
- Completed: T06, T07, T10, T11, T22, T23, T24, T27, T30, T31 (10 of 34).
- In progress: T20 (full PDF, background).
- Remaining high-value: T13 (linbox/fflas/givaro + optional libs),
  T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T16/T17 (doctest dispatcher),
  T29 (Jupyter), T12a-d, T21, T25/T26, T28/T32.
