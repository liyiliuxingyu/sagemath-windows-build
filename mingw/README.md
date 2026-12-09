# MinGW-w64 build track (future work, not started)

This directory is a placeholder for a possible **from-scratch MinGW-w64**
build of SageMath on Windows. Nothing here is built or verified yet; the
working, verified track is the native MSVC/clang-cl build in `../msvc/`.

## Why a separate track

The MSVC track deliberately avoided MinGW, but a MinGW-w64 build (MSYS2
`mingw-w64-x86_64-gcc`) is interesting because many Sage dependencies
(GAP, Givaro, FFLAS-FFPACK, LinBox, ...) are GNU autotools/GCC-oriented and
build more naturally in that environment. It also allows reusing upstream
Sage-on-Windows recipes.

## Sketch of the build

1. **Toolchain**: MSYS2 + `mingw-w64-x86_64-gcc`/g++/gfortran, cmake, ninja,
   meson, pkg-config; Python 3.12 built for MinGW or a CPython-compatible
   setup (CPython itself is MSVC-built; extension ABI must match).
2. **Dependencies** (build from source with the MinGW toolchain where no
   MinGW package exists): GMP, MPFR, MPC, FLINT, NTL, PARI/GP, Singular,
   Givaro, FFLAS-FFPACK, LinBox, GAP (kernel), cypari2, ...
3. **Sage source**: apply the generic parts of
   `../msvc/sage-patches/` (LLP64 fixes, platform guards) and revert the
   MSVC-specific ones (`/FI` preludes, `__declspec`, `msvc_prelude_*.h`,
   `.lib` build scripts).
4. **Known hard parts**: GAP kernel port, Singular/factory build, Python
   extension ABI (MSVC-built CPython vs MinGW gcc), BLAS/LAPACK linkage,
   and the packaging of the resulting tree.

## Suggested repository layout for this track


    mingw/
      README.md            (this file)
      scripts/             (toolchain bootstrap, dependency builds)
      patches/             (MinGW-specific source patches)
      notes/               (results, problems, comparisons with MSVC)

Contributions/experiments are welcome; keep them isolated from `../msvc/`.