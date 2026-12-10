## 115. Round 10: T83 (gftables install) and T76 (Givaro) complete; T84 regression running

### T83 - reproducible gftables installation (completed)
- New `install_gftables.py` / `install_gftables.bat`: copies the 146 factory
  GF addition tables from `subprojects/singular/factory/gftables` into
  `$SAGE_LOCAL/share/singular/gftables` and
  `<port>/install/share/singular/gftables`; fails loudly if the source is
  missing; sanity-checks the GF(2^6) table `64`.
- `sage/libs/singular/singular.pyx`: gftable directory is now resolved from
  `SAGE_LOCAL/share/singular` first, then the legacy install path, and
  passed to the exported `set_gftable_dir()` via ctypes (references kept
  alive).
- `run_verify.bat` runs the installer automatically after re-applying the
  editable-loader patch; ENVIRONMENT/PORT_BUILD (EN + zh) document the step.
- Verification: after rebuilding the singular pyd, the previously crashing
  GF(2) function-field example (space_of_holomorphic_differentials) runs and
  returns the expected 3-dimensional space.

### T76 - Givaro core MSVC build (completed by givaro-builder)
- 36/36 translation units compile with clang-cl 19.1.7 + MSVC link.exe
  (/std:c++17 /MD /O2); static givaro.lib (847 KB) is produced in
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc`.
- Acceptance test `test_givaro.cpp` passes (Integer add/sub/mul/div-mod/gcd/
  pow/string with 30-digit operands; ZRing<Integer>; Modular<Integer> in
  Z/1000000007Z).
- Bilingual report: `T76_GIVARO_REPORT.md` / `.zh-CN.md` (components, LLP64
  caveat, static /MT gmpxx / GMP_NO_CXX decimal-only I/O, revised effort).
- Not yet: Sage Cython integration (element_givaro/finite_field_givaro),
  FFLAS-FFPACK and LinBox.

### T84 - regression rerun in progress
- 28 previously crashing/failing files are being re-run with the fixed
  gftables + GF(2^e) matrix fallback (tag t71fix).  Results will refresh
  doctest_baseline_state.json, the T59 classification report and the counts.
