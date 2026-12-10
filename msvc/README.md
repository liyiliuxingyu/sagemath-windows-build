# MSVC build track

Native Windows build of SageMath 10.10 with MSVC 19.29 / clang-cl (MSVC ABI).
No WSL, Cygwin, MSYS2 or MinGW is used in this track.

## Layout

| path | contents |
|---|---|
| `scripts/` | build, patch, verification and one-off task scripts used during the port |
| `portable/` | relocatable-bundle verification scripts (`verify_bundle.bat`) |
| `winports/` | asset build scripts for Givaro, GAP and FFLAS-FFPACK/LinBox |
| `sage-patches/` | modified Sage 10.10 source files + unified patch against the official 10.10 source |

## Build order

1. **Environment**: `env_sage_dev.bat` activates the `sage-dev` conda
   environment and sets SAGE_* variables (adapt the hard-coded `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\...`
   paths). The reference machine has a 4 GB RAM / Windows 10 x64 setup.
2. **Givaro 4.2.0** (`winports/givaro-msvc`): build `givaro.lib` with
   clang-cl; needed by the `element_givaro` / `hom_finite_field_givaro`
   modules.
3. **GAP 4.16.1**: the official Windows GAP runtime tree is Cygwin-built;
   the native `libgap.dll` is rebuilt from the GAP 4.16.1 sources with
   clang-cl (`rebuild_gap_clean.bat`, `rebuild_gap_all.bat`,
   `gap_link_attempt3.bat`, `gap_link_exe.bat`, `prep_gap_lib.bat`,
   `make_libgap_lib.bat`, `recompile_gap_shims.bat`). `patch_gap_runtime.py`
   applies the GAP-library-side patch (dummy `UNIXSelect` binding).
4. **FFLAS-FFPACK 2.5.0 / LinBox 1.7.0**: run
   `scripts/fflas_linbox_msvc_setup.py` to stage/patch the header trees into
   `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\{fflas-msvc,linbox-msvc}`; `scripts/build_linbox_native.bat`
   builds `liblinbox.lib` and the three LinBox-dependent Sage modules with
   Cython + clang-cl (the meson project compiler `cl` cannot compile the
   LinBox headers); `scripts/patch_install_plan_linbox.py` registers them in
   the meson-python editable install plan.
5. **Sage 10.10 source**: apply `sage-patches/` to a pristine
   `sagemath-10.10/src`; configure/build with meson-python inside the
   `sage-dev` environment.
6. **Post-build**: install Singular gftables, re-run
   `scripts/patch_install_plan_linbox.py` after any meson reconfigure.

## Verification

- `scripts/run_verify.bat` - editable-loader patch, gftables, doctor,
  verify --quick, check_final, doctest sample.
- `scripts/run_ci.bat --with-check-final` - full CI (doctor / verify_quick /
  check_final); last recorded result: **PASS**.
- `scripts/run_doctest_baseline.py`, `make_classification.py`, `ci_check.py`,
  `check_final.py`, `port.py` - baseline and regression tooling.

See `../docs/STATUS.md`, `../docs/HANDOFF.md` and `../docs/BILINGUAL_INDEX.md`
for the complete engineering history (sections 1-136).