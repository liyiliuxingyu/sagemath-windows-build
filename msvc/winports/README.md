# winports assets (MSVC track)

Build scripts for the native Windows dependencies. These are copies of the
scripts used on the development machine; paths are machine-specific and may
need adapting.

## Givaro 4.2.0 (`givaro-msvc/`)

- `full_build.bat` / `build_all.bat` / `compile_one.bat` / `link_all.bat` -
  clang-cl build of the Givaro core library (`givaro.lib`).
- `stage_headers.bat` - stage Givaro headers for Sage modules.
- Header patches applied by T86/T92 (recint `MG_DEFAULT` fallback,
  `givcategory.h` include, uniform 64-bit `pid_t`) are documented in
  `../docs/T92_FFLAS_LINBOX_MODULES.md`; the corresponding shim prelude is
  `D:\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h`.

## GAP 4.16.1 (`gap-msvc`)

Scripts live at the repository root (`rebuild_gap_*.bat`, `gap_link_*.bat`,
`compile_gap_main.bat`, `prep_gap_lib.bat`, `make_libgap_lib.bat`,
`recompile_gap_shims.bat`). They compile the GAP kernel sources in
`D:\sn\winports\gap-msvc\src` with clang-cl and link `libgap.dll` from
`gap_native_exact.def`; the official GAP library tree
(`winports/gap/runtime/opt/gap-4.16.1`) provides the GAP language level.

## FFLAS-FFPACK 2.5.0 / LinBox 1.7.0

- `../../scripts/fflas_linbox_msvc_setup.py` - stage the header trees into
  `winports/fflas-msvc` and `winports/linbox-msvc` and apply the
  MSVC-compatibility patches.
- `../../scripts/build_linbox_native.bat` - build `liblinbox.lib` (5 sources)
  and the three LinBox-dependent Sage extension modules with clang-cl.
- `../docs/T92_FFLAS_LINBOX_MODULES.md` - details and validation results.