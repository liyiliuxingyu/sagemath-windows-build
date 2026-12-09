## 123. Givaro integrated into Sage (ok 224, CI PASS)

### Integration (T86)
- src/meson.build: on Windows the givaro dependency is now a
  declare_dependency pointing at the T76 build
  (D:/sn/winports/givaro-msvc): staged headers, shim dir, msvc_prelude_sage.h,
  -D__GIVARO_GMP_NO_CXX, and givaro.lib.
- finite_rings/meson.build: givaro C++ modules use cpp_std=c++17.
- staged givaro header givintnumtheo.inl: three unqualified member calls
  qualified with this-> for MSVC two-phase lookup.
- new shim/msvc_prelude_sage.h has only the uint typedef (PARI already
  provides a compatible 64-bit ulong).
- element_givaro and hom_finite_field_givaro modules now build and import;
  GF(9, 'a', implementation='givaro') -> FiniteField_givaro_with_category.

### Verification
- Doctests now pass: element_givaro.pyx (249 tests), finite_field_givaro.py
  (122), hom_finite_field_givaro.pyx (44), residue_field_givaro.pyx (30).
- finite_rings regression rerun: **ok 218 -> 224**, test failures 23 -> 18;
  state: ok 224 / expected 15 (JSON 17) / other 43
  (crash-stack 2, crash-av 10, timeout 6, aborted 7, test-fail 18).
- Capability matrix: 139 features / **present 114** / absent 25 / errors 0
  (sloane_database present; rpy2 intentionally absent until R is installed).
- Final CI: **PASS** (doctor 0.2s, verify_quick 7.4s, check_final 102.8s).

### Docs
- Bilingual report T86_GIVARO_INTEGRATION.md / .zh-CN.md (indexed).
- Removed the four givaro files from doctest_baseline_expected.json
  (17 entries remain).
