# linbox / Givaro / FFLAS-FFPACK port assessment (T63)

English original. Chinese translation: [LINBOX_PORT_ASSESSMENT.zh-CN.md](LINBOX_PORT_ASSESSMENT.zh-CN.md).

## Goal
Port Givaro -> FFLAS-FFPACK -> LinBox with MSVC to unlock the 7 missing Cython
modules (`matrix_modn_dense_float/double`, `matrix_rational_sparse`,
`element_givaro`, `hom_finite_field_givaro`, `pbori`, `polynomial_zz_pex`) and
the corresponding features.

## Findings (round 4)
- conda-forge has givaro / fflas-ffpack / linbox / brial but **no win-64
  builds**; no pre-built binaries can be unpacked.
- Sources were downloaded from GitHub (SSL revocation workaround) and
  extracted to `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src`:
  - givaro-4.2.0 (970 KB)
  - fflas-ffpack-2.5.0 (1.1 MB)
  - linbox-1.7.0 (2.3 MB)
- All three use **GNU autotools** (`configure` + `Makefile.in`), no CMake and
  no MSVC project files.  They assume POSIX compilers, `unistd.h`, `fork`,
  GNU make, and use C++ templates heavily.
- Dependencies: GMP (available), NTL/FLINT (available), BLAS/LAPACK (partial
  via conda), plus optional BLAS implementations.

## Assessment
- A native MSVC port is feasible in principle using the existing
  `msvc_compat.h` / posixshim approach, but it requires, per library: configure
  detection replacement, manual compilation of 100+ C++ template files, and
  fixing many POSIX/GNU-isms.  Estimated effort: **weeks (L+)**, with a high
  risk of ABI/template issues (similar to the factory/GAP ports already done,
  but larger).
- No maintainable short-term path: the conda-forge projects do not support
  Windows/MSVC, and MinGW/MSYS2 are excluded by the project constraints.

## Recommendation
1. Do not attempt the full stack in this round; record as a known limitation.
2. If needed later, start with **Givaro only** (smallest), then FFLAS, then
   LinBox; each as a separate task with its own MSVC compatibility layer.
3. Until then, `matrix_*` variants fall back to the libsingular implementations
   (available) and the givaro/pbori/fmpz_pex modules remain unavailable.
