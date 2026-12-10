## 136. T92: native FFLAS-FFPACK / LinBox modules completed

### Built
- FFLAS-FFPACK 2.5.0 header tree (header-only) staged/patched at
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc` (native config, reference CBLAS shim,
  MSVC parallel macros, aligned allocator, rns-double loop rewrite).
- LinBox 1.7.0 header tree + `liblinbox.lib` from its five library sources
  (`linbox/util/{error,debug}.C`, `linbox/dummy.C`,
  `linbox/randiter/mersenne-twister.C`,
  `linbox/algorithms/diophantine-solver.C`) built with clang-cl.
- Givaro/shim fixes: `MG_DEFAULT` fallback, `givcategory.h` include,
  uniform 64-bit `pid_t`, `omp.h` stub, `_udiv128` shim.

### Sage modules (manual Cython + clang-cl, registered in editable plan)
- `matrix_modn_dense_float`: 35/35 doctests pass.
- `matrix_modn_dense_double`: 41/41 doctests pass.
- `matrix_rational_sparse`: 102/102 doctests pass.
- `matrix_space.py`: restored upstream LinBox implementation selection
  (`linbox`, `linbox-float`, `linbox-double`) and upstream `Z/N` default
  selection; 475 tests with only 3 pre-existing m4rie/gf2e failures.
- `matrix0.pyx`: `_change_implementation` now passes (2 remaining hash
  differences are pre-existing environment/version issues).
- Full CI **PASS** (check_final 93.4 s).

### Reproducibility
- `build_linbox_native.bat`, `patch_install_plan_linbox.py`,
  `fflas_linbox_msvc_setup.py`; `run_verify.bat` re-registers the modules
  in the editable install plan.
- Report: `T92_FFLAS_LINBOX_MODULES.md` / `.zh-CN.md`.
