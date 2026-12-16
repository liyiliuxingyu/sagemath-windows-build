# MinGW-w64 build track — SageMath 11.0.rc0 (completed 2026-12-16)

This directory documents the from-scratch **MinGW-w64/UCRT64** build of SageMath 11.0.rc0.

- Build/release report: [../docs/MINGW64_SAGE_11.0rc0.md](../docs/MINGW64_SAGE_11.0rc0.md)
- Release: https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-11.0rc0-2026-12-16
- Scripts and installer sources: `11.0rc0/scripts/`, `11.0rc0/installer_files/`
- Plan: `11.0rc0/MINGW64_FULL_SAGE_PLAN.md`

## Deliverables (release assets)

- `SageMath-11.0.rc0-win64-setup.exe` (single EXE installer)
- `SageMath-11.0.rc0-win64-portable.7z` (portable)
- `sagemath-11.0rc0-cp312-cp312-win_amd64.whl`
- `sagemath-11.0rc0-cp313-cp313-win_amd64.whl`
- `sagemath-11.0rc0-cp314-cp314-mingw_x86_64_ucrt_gnu.whl`
- `sagemath-11.0rc0-cp315-cp315-win_amd64.whl`
- `SHA256SUMS.txt`, README/gate reports

## Included optional components

- GAP 4.16.1 MinGW-native kernel + full GAP package set (157 package directories; Cygwin external executables removed)
- gfan 0.6.2 (55 `.exe` dispatchers, stripped; `.exe` dispatch fix)
- fpylll 0.6.4, pplpy + ppl, cvxopt 1.3.3 for cp312/cp313/cp314/cp315
- Maxima/ECL, PARI/GP, Singular, FLINT, and the full Sage 11.0.rc0 core

## Purity

Sage/Maxima/ECL/GAP/readline/gfan and all runtime binaries are MinGW-w64/UCRT64; no Cygwin or MSYS2 components are bundled. Official CPython 3.12/3.13/3.15 and PyPI binary dependencies (numpy/scipy) are external wheels, as is standard for Windows Python packaging. Commercial/LaTeX external Sage features (Magma, Maple, Mathematica, Matlab, LaTeX, ...) are not bundled.

