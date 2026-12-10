# T86 - integrating the Givaro core library into Sage

English original. Chinese translation: [T86_GIVARO_INTEGRATION.zh-CN.md](T86_GIVARO_INTEGRATION.zh-CN.md).

The Givaro 4.2.0 core library built natively with clang-cl/MSVC in T76
(`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc`) is now linked into Sage's Cython modules.

## Build-system changes (port-local patches)
- `src/meson.build`: on Windows, `givaro` is a `declare_dependency` with
  compile args pointing at the staged headers
  (`D:/sn/winports/givaro-msvc/include`), the shim include dir, the Sage
  variant of the MSVC prelude (`msvc_prelude_sage.h`) and
  `-D__GIVARO_GMP_NO_CXX`, and link arg
  `D:/sn/winports/givaro-msvc/givaro.lib`.
- `src/sage/rings/finite_rings/meson.build`: the C++ givaro modules are built
  with `cpp_std=c++17` (matching the standalone T76 build).
- `D:/sn/winports/givaro-msvc/include/givaro/givintnumtheo.inl`: three
  unqualified member calls (`areEqual`, `init`) were qualified with `this->`
  for MSVC two-phase name lookup.
- `D:/sn/winports/givaro-msvc/shim/msvc_prelude_sage.h`: new prelude that only
  typedefs `uint` (PARI already provides a compatible 64-bit `ulong`; the
  standalone prelude's `ulong` typedef conflicted with parigen.h).

## Results
- `element_givaro.cp312-win_amd64.pyd` and
  `hom_finite_field_givaro.cp312-win_amd64.pyd` build and import.
- `GF(9, 'a', implementation='givaro')` returns
  `FiniteField_givaro_with_category` with modulus `x^2 + 2*x + 2`.
- Doctests: **element_givaro.pyx, finite_field_givaro.py,
  hom_finite_field_givaro.pyx, residue_field_givaro.pyx all pass**
  (previously 58/45/18/2 failures respectively).
- finite_field_constructor.py: failures drop from 5 to 1 (the remaining one is
  the unrelated large-characteristic GF(next_prime(2^63)^6) LLP64 case).

## Remaining
- FFLAS-FFPACK and LinBox are still not built; matrix implementations continue
  to use FLINT fallbacks, and `sage.libs.linbox` remains absent.
- Givaro is a static library linked into the two modules; a shared/install
  layout is future work for packaging.
