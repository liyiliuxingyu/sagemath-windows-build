## 113. T71/T72 progress: gftables root cause + GF(2^e) matrix fallback

### Fix 1: missing factory GF addition tables (major root cause of 0xC0000409)
- Symptoms: doctests containing GF(2^n) arithmetic aborted with
  `can not open GF(q) addition table: gftables/64` followed by
  `failed assertion inputfile` in `subprojects/singular/factory/gfops.cc:115`
  and process exit 0xC0000409 (STATUS_STACK_BUFFER_OVERRUN).
- Root cause: the factory GF addition tables were never installed and
  `set_gftable_dir()` was never called on native Windows, so factory fell back
  to `feFopen("gftables/<q>")`, which could not resolve the path.
- Fix: copied `subprojects/singular/factory/gftables` (146 files) to
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\share\singular\gftables` and added a
  ctypes call to the exported `set_gftable_dir()` of libSingular.dll in
  `sage/libs/singular/singular.pyx` (right after `siInit`), pointing at
  `$SINGULAR_ROOT_DIR/share/singular/`; reference to the ctypes DLL/bytes is
  kept alive in a module global.
- Effect: GF(2^n) arithmetic works; previously crashing files now run
  (place.py: all tests passed; place_polymod.py: from crash to 1 failing
  doctest; divisor.py: from crash to 2 failing doctests).

### Fix 2: m4rie-backed GF(2^e) matrix access violations
- Symptoms: `matrix(GF(4), ...).rank()/left_kernel()/echelon_form()/multiply()`
  crashed with 0xC0000005 inside `Matrix_gf2e_dense`; simple ops (entry,
  transpose, add, det) worked.  Reproduced as a minimal example.
- Cause: the vendored m4rie sources (compiled into matrix_gf2e_dense on
  this port) crash when linked against the conda-forge m4ri DLL; version
  swaps (20200125 headers) are not compatible with the vendored m4rie.
- Workaround: `sage/matrix/matrix_space.py` now uses the generic dense
  matrix implementation for GF(2^e) by default on native Windows; the m4rie
  implementation can be re-enabled with `SAGE_ENABLE_GF2E_DENSE=1` once the
  ABI issue is fixed.
- Effect: `echelon_matrix.pyx` now passes all doctests (was 0xC0000005).

### Remaining crashes (next steps for T71/T72)
- 0xC0000409 still observed in: bernoulli_mod_p.pyx, fraction_field_element.pyx,
  function_field.py (additional deep-recursion/stack paths).
- 0xC0000005 still observed in: element_pari_ffelt.pyx, finite_field_pari_ffelt.py
  (PARI finite-field wrapping) and related finite-field modules.
