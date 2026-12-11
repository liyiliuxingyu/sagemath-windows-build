## 144. MinGW-w64 SageMath runnable + portable package published

Built a genuinely runnable MinGW-w64 build of SageMath using the MSYS2
UCRT64 repository (gcc 16.2.0, Python 3.14.10): the modular **passagemath
10.8.15** distribution with 40 passagemath packages.

Local install: `toolchains/msys64` (UCRT64) with launcher
`toolchains/mingw-sage/sage.cmd`; a locally generated `sage/all.py` provides
the upstream aggregator (MSYS2 packages do not ship `sage.all`), and the
launcher creates `DOT_SAGE/init.sage` so the interactive REPL has the Sage
namespace.

Validation: `--version` -> passagemath 10.8.15; `factor(2024)` -> 2^3*11*23;
matrix det -2; GF(7) polynomial factorization; binomial/2^100; Petersen
graph; interactive REPL.

Packaging: portable split-7z `sagemath-mingw64-passagemath10.8.15.7z.001`
(756 MiB; 3.76 GiB extracted; SHA-256
`fb40d3c870f5814287f508b37ce792d36bd86423641941c5ad7033c23e668ed4`),
release tag `mingw64-sage-2026-12-11`; verified after relocation and
extraction.

Known gaps: MSYS2 passagemath set has no PARI/cypari2, GAP, Singular
interface or permutation-group distributions (QQ polynomial factorization
unavailable). Details: `docs/MINGW64_SAGE.md`.
