# SageMath MinGW-w64 (UCRT64) portable package - passagemath 10.8.15

Self-contained MinGW-w64 build of SageMath (passagemath modular distribution),
built with gcc 16.2.0 (UCRT64) and Python 3.14.10 via MSYS2.

## Contents

- `sagemath-mingw64-passagemath10.8.15.7z.001` - complete portable bundle
  (7-Zip archive, 757 MiB compressed, 3.76 GiB extracted)
- SHA256: `fb40d3c870f5814287f508b37ce792d36bd86423641941c5ad7033c23e668ed4`

## Install / use

1. Extract with 7-Zip:
   `7z x sagemath-mingw64-passagemath10.8.15.7z.001`
2. Run:
   `SageMath-MinGW64-10.8.15\sage.cmd --version`
   `SageMath-MinGW64-10.8.15\sage.cmd -c "print(factor(2024))"`
   `SageMath-MinGW64-10.8.15\sage.cmd`   (interactive)

The bundle is relocatable: copy the extracted folder to any Windows x64 path
(verified after relocation and after extraction from the archive).

## Verified

- `sage.cmd --version` -> passagemath 10.8.15 (2026-11-29)
- `sage.cmd -c "print(factor(2024))"` -> `2^3 * 11 * 23`
- `matrix(QQ,[[1,2],[3,4]]).det()` -> `-2`
- `R.<x>=PolynomialRing(GF(7)); factor(x^3-1)` -> `(x + 3) * (x + 5) * (x + 6)`
- `binomial(10,3), 2^100`, Petersen graph 10 vertices/15 edges
- interactive REPL with `from sage.all import *` preloaded

## Limitations

The MSYS2 UCRT64 passagemath package set has no PARI/cypari2, GAP, Singular
interface or permutation-group distributions installed, so e.g. polynomial
factorization over QQ is unavailable. Integer factorization and GF(p)
polynomial factorization work.
