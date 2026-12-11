# MinGW-w64 SageMath portable package (passagemath 10.8.15)

Date: 2026-12-11.

## Status: runnable MinGW-w64 SageMath published

A genuinely runnable MinGW-w64 build of SageMath is available as the modular
**passagemath 10.8.15** distribution from the MSYS2 UCRT64 repository:

| item | value |
|---|---|
| compiler | gcc 16.2.0 (MinGW-w64, UCRT runtime) |
| Python | 3.14.10 (UCRT64) |
| SageMath | passagemath 10.8.15 (Release Date 2026-11-29) |
| local install | `toolchains/msys64` (MSYS2 UCRT64 environment) |
| launcher | `toolchains/mingw-sage/sage.cmd` |
| release | https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11 |
| asset | `sagemath-mingw64-passagemath10.8.15.7z.001` (757 MiB compressed, 3.76 GiB extracted) |
| SHA-256 | `fb40d3c870f5814287f508b37ce792d36bd86423641941c5ad7033c23e668ed4` |

## Extending the MSYS2 package set

The MSYS2 UCRT64 repository provides 40 `python-passagemath-*` packages
(categories, objects, modules, flint, ntl, gsl, glpk, highs, graphs,
combinat, plot, polyhedra, ...). PARI/cypari2, GAP, Singular interface and
permutation-group distributions are not in that set, so those features are
not available in this build.

## Verified commands

```text
$ sage.cmd --version
passagemath version 10.8.15, Release Date: 2026-11-29
$ sage.cmd -c "print(factor(2024))"
2^3 * 11 * 23
$ sage.cmd -c "print(matrix(QQ,[[1,2],[3,4]]).det())"
-2
$ sage.cmd -c "R.<x>=PolynomialRing(GF(7)); print(factor(x^3-1))"
(x + 3) * (x + 5) * (x + 6)
$ sage.cmd -c "print(binomial(10,3), 2^100)"
120 1267650600228229401496703205376
$ sage.cmd -c "G=graphs.PetersenGraph(); print(G.n_vertices(), G.n_edges())"
10 15
```

The interactive `sage:` REPL works as well (an `init.sage` with
`from sage.all import *` is created by the launcher; the MSYS2 packages do
not ship the upstream `sage.all` aggregator, so `sage/all.py` was generated
locally).

## Portable bundle

Layout after extraction:

```
SageMath-MinGW64-10.8.15/
  sage.cmd          (relative launcher: sets HOME/DOT_SAGE under msys64/home)
  README.md
  msys64/
    usr/ ucrt64/ etc/ var/   (MSYS2 runtime + UCRT64 passagemath)
```

The bundle was verified after relocation (copied to another path) and after
extraction from the archive; both `sage.cmd --version` and
`sage.cmd -c "print(factor(2024))"` succeed.

## Limitations

- Polynomial factorization over QQ needs PARI (`sage.libs.pari`), which is
  not in the MSYS2 passagemath set; integer factorization and GF(p)
  polynomial factorization work.
- No GAP and Singular interfaces, no permutation-group distribution.
- Packaging as `SageMathSetup.exe` (Inno Setup/NSIS) has not been done yet;
  the portable split-7z archive is the current installable package.

## Next steps

- Build PARI/GAP/Singular (and the matching passagemath distributions) for
  UCRT64, or assemble a full SageMath 10.10 MinGW-w64 build from source
  (weeks of work).
- Create Windows installers for the existing MSVC-wheel ABIs
  (cp312/cp313/cp314) if that interpretation of the Python 3.12/3.13/3.14
  installer request is preferred.
