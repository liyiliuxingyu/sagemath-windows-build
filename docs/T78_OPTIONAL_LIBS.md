# T78 — Optional-library re-screening (33 absent features)

Task: **T78 [P1] Re-screen the 33 features reported absent by the P2 capability matrix**
(`CAPABILITY_MATRIX.md`, snapshot 2026-12-06), and install / verify every item that is
reachable on native Windows (PyPI win_amd64/cp312 wheels, conda-forge win-64 packages,
or portable upstream sources).

- Date: 2026-12-08
- Host: native Windows x86_64, Python 3.12.13 (conda env `sage-dev`), MSVC 2019 BuildTools 14.29, ECL 24.5.10
- Sage: 10.10 (editable source tree `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10`)
- Environment activation: `call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat`
- PyPI index used for installs: `https://mirrors.aliyun.com/pypi/simple/`
- Conda availability checked with `https://api.anaconda.org/package/conda-forge/<name>`
- GitHub/sources fetched with `curl --ssl-no-revoke`
- **This task did not rebuild the capability matrix** (the lead agent owns that). It only
  re-screened the features and reports recommendations.

## 1. Summary

| Metric | Count |
|---|---|
| Features re-screened | 33 |
| **Newly made present by this task** | **8** |
| Still absent — not portable to this Windows build (or not attempted) | 25 |
| Matrix rebuild recommended | yes (8 features will flip to present) |

Newly present after this task:
`benzene`, `buckygen`, `kenzo`, `mathics`, `plantri`, `rpy2`, `rubiks`, `sloane_database`.

Still absent: `32_bit`, `brial`, `cplex`, `csdp`, `flatter`, `fricas`, `gap_package_atlasrep`, `gap_package_hap`, `giac`, `gurobi`, `jupymake`, `khoca`, `macaulay2`, `magma`, `maple`, `mathematica`, `matlab`, `octave`, `ptyprocess`, `rankwidth`, `regina`, `sage.libs.giac`, `sage.libs.linbox`, `sage_numerical_backends_coin`, `scilab`.

## 2. Per-feature screening table

Legend — "win-64 availability": what an official Windows artifact exists for (PyPI wheel /
conda-forge win-64 / upstream source); "action": what was actually done here; "result":
the final Sage feature probe result on this host.

| # | Feature | Source / win-64 availability | Action taken | Verification result | Conclusion |
|---|---|---|---|---|---|
| 1 | 32_bit | n/a — probe is `sys.maxsize <= 2**32` (sage/features/bitness.py) | none | probe returns False by design on win64 | **Absent by definition**, cannot be made present; not a gap |
| 2 | benzene | upstream `benzene-20130630.tar.bz2` (Sage mirror); pure C | **built with MSVC 2019** (POSIX header shims); installed benzene.exe in env Scripts | FEATURE benzene True; `benzene 2 p` emits planar_code payload | **Now present** |
| 3 | brial | conda-forge brial has no win-64 build; feature is a BuildModule for `sage.rings.polynomial.pbori.pbori` | none | feature disabled at build time (`brial_enabled` False), module not built | Absent — requires sagelib rebuild with libbrial (out of scope) |
| 4 | buckygen | upstream `buckygen-1.1.zip` (Sage mirror); pure C | **built with MSVC 2019** after converting 29 C99 VLA sites to fixed-size arrays + POSIX shims; installed buckygen.exe | FEATURE buckygen True; `buckygen -d 22d` prints "Number of fullerenes generated with 13 vertices: 0" | **Now present** |
| 5 | cplex | PyPI `cplex` 22.2.0.1 has cp312-win_amd64 wheel (32.7 MB) — the IBM solver library | not installed: the Sage feature needs the separate Cython SPKG `sage_numerical_backends_cplex`; this sagelib has no cplex backend module | FEATURE cplex False | Absent — library installable, backend module not built |
| 6 | csdp | upstream github.com/dimpase/csdp (autotools, needs BLAS); no PyPI; no conda-forge win-64 | not attempted (time-boxed); MSVC + env OpenBLAS would be the route | probe needs `theta` executable in PATH | Absent — **candidate for a follow-up build task** |
| 7 | flatter | no SPKG in `build/pkgs` of Sage 10.10; PyPI flatter 0.0.3 is unrelated; no conda-forge win-64 | none | flatter executable not found | Absent — no Windows artifact upstream; not feasible |
| 8 | fricas | conda-forge has **win-64** builds (fricas 1.4.0, 3 files), runtime needs ECL + prefix relocation; source build needs autotools + C toolchain | not attempted | fricas executable not found | Absent — theoretically reachable via conda-forge unpacking; follow-up |
| 9 | gap_package_atlasrep | GAP packages; GAP runtime blocked by MSYS2/Cygwin ABI (T02/T03) | none | cannot be probed (libgap cannot initialise in native Python) | Absent — blocked by GAP port (already in matrix) |
| 10 | gap_package_hap | idem | none | idem | Absent — blocked by GAP port |
| 11 | giac | official Windows installer xcaswininst.exe (NSIS, 260 MB); no conda-forge win-64; no PyPI | download started, but upstream server gave ~20 KB/s (2.6 MB in 2 min) so aborted; 7-Zip 26.06 can unpack NSIS | probe needs giac executable in PATH | Absent — feasible in principle (NSIS unpack + PATH); blocked by download bandwidth here |
| 12 | gurobi | PyPI `gurobipy` 14.0.0 has cp312-win_amd64 wheel (10.4 MB) | not installed: feature needs the separate Cython SPKG `sage_numerical_backends_gurobi` (no backend in this sagelib) | FEATURE gurobi False | Absent — same situation as cplex |
| 13 | jupymake | PyPI JuPyMake 0.9 sdist only; requires polymake (no native-Windows polymake) | none | JuPyMake not importable | Absent — infeasible without polymake |
| 14 | kenzo | upstream `kenzo-1.1.10.tar.gz` (GitHub) + local ECL 24.5.10 | **built monolithic Kenzo** with ECL/ASDF (`kenzo.fasc`, 1,048,185 B); installed in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\kenzo; set KENZO_FAS in env_sage_dev.bat | FEATURE kenzo True; standalone ECL `(cat:sphere 2)` -> [K1 Simplicial-Set]; embedded ECL require succeeds | **Now present** |
| 15 | khoca | PyPI sdist 1.5 only (28 wheels, none win_amd64); setup.py Windows branch hardcodes C:\msys64 GMP/PARI paths; C++ extension | `pip install khoca` attempted via aliyun; wheel build did not complete (killed after >8 min) | import khoca unavailable | Absent — no Windows wheel, no msys64 toolchain, C++/PARI build not viable here |
| 16 | macaulay2 | no native Windows build | none | sage.interfaces.macaulay2 not functional | Absent — not feasible |
| 17 | magma | commercial (license required) | none | interface not functional | Absent — not feasible |
| 18 | maple | commercial (license required) | none | interface not functional | Absent — not feasible |
| 19 | mathematica | commercial (license required) | none | interface not functional | Absent — not feasible |
| 20 | mathics | PyPI Mathics3 10.0.1 py3-none-any (+ pure-Python deps) | **pip installed** via aliyun mirror (Mathics3, Mathics3_Scanner, pint, Pympler, palettable, Timed-Threads, flexcache, flexparser, tzlocal, chardet) | FEATURE mathics True (import mathics works) | **Now present** (import-level probe; see limitations) |
| 21 | matlab | commercial (license required) | none | interface not functional | Absent — not feasible |
| 22 | octave | conda-forge octave has no win-64; official Windows installer exists; Sage interface is interactive/pexpect | none | octave not on PATH | Absent — not attempted (heavy install, interface risk) |
| 23 | plantri | upstream `plantri58.tar.gz` (ANU); single-file C | **built with MSVC 2019**; installed plantri.exe | FEATURE plantri True; `plantri 4` -> "1 triangulations written" | **Now present** |
| 24 | ptyprocess | PyPI 0.7.0 pure wheel — already installed in the env | tested import | import ptyprocess fails: ModuleNotFoundError: No module named 'fcntl' | Absent — ptyprocess is POSIX-only; Windows port uses pywinpty/ConPTY instead |
| 25 | rankwidth | Sage SPKG rw; conda-forge rw has no win-64; feature is a BuildModule for `sage.graphs.graph_decompositions.rankwidth` | none | module not built (`rankwidth_enabled` False) | Absent — requires sagelib rebuild with librw (out of scope) |
| 26 | regina | PyPI regina 7.4.1: **no cp312 (or abi3) win_amd64 wheel for any release**, no sdist; conda-forge has no regina | none | import regina fails | Absent — no Windows wheel; building Regina C++ from source is a large project |
| 27 | rpy2 | PyPI metapackage 3.6.9 (pure) + rpy2-rinterface 3.6.7 cp312-win_amd64 wheel + rpy2-robjects pure wheel | **pip installed** via aliyun mirror | FEATURE rpy2 True (import rpy2 works) | **Now present** (import-level; full use needs an R installation) |
| 28 | rubiks | upstream `rubiks-20070912-unix.tar.bz2` (Sage package release); mixed C/C++ | **built all 6 binaries with MSVC 2019** (optimal needed a sigsetjmp shim); installed cu2, size222, optimal, mcube, dikcube, cubex | FEATURE rubiks True (JoinFeature of all six) | **Now present** |
| 29 | sage.libs.giac | JoinFeature of giac + a compiled `sage.libs.giac` module (libgiac C++ binding) | none | compiled module not built | Absent — needs libgiac + sagelib rebuild; CLI extraction alone cannot enable it |
| 30 | sage.libs.linbox | compiled LinBox module; blocked per LINBOX_PORT_ASSESSMENT.md | none | module not built | Absent — blocked by LinBox/Givaro/FFLAS-FFPACK port |
| 31 | sage_numerical_backends_coin | PyPI sdist only (Cython); needs Cbc; conda-forge coin-or-cbc **does** have win-64 builds | none | backend not built; MixedIntegerLinearProgram(solver='coin') fails | Absent — backend SPKG needs a Windows Cython build against sagelib |
| 32 | scilab | official Windows installer exists; conda-forge scilab has no win-64; Sage interface is pexpect-based | none | scilab not on PATH | Absent — not attempted |
| 33 | sloane_database | OEIS stripped.gz (34.0 MB) + names.gz (7.9 MB) from oeis.org; installed as sloane-oeis.bz2 / sloane-names.bz2 | **downloaded and installed** with SloaneEncyclopedia.install_from_gz into %USERPROFILE%\.sage\db\sloane | FEATURE sloane_database True; SloaneEncyclopedia[60843] -> [1, 6, 21, 107, 47176870]; sequence_name(1) -> Number of groups of order n. | **Now present** |

## 3. What was installed / changed in the environment

### 3.1 Binaries added to `sage-dev` (on PATH via Scripts)

| Binary | Built from | Size (bytes) |
|---|---|---|
| plantri.exe | plantri 5.8 (cl /std:c17 /O2 plantri.c) | 353,280 |
| buckygen.exe | buckygen 1.1 (VLA-patched buckygen.c) | 307,200 |
| benzene.exe | benzene 20130630 | 167,936 |
| cu2.exe, mcube.exe, cubex.exe | rubiks 20070912 (C++ parts) | 193,024 / 227,328 / 218,112 |
| optimal.exe, dikcube.exe, size222.exe | rubiks 20070912 (C parts) | 208,896 / 151,552 / 127,488 |

MSVC came from env_sage_dev.bat (VC 2019 BuildTools). Three small shim headers
(`sys/times.h`, `unistd.h`, `jmp_shim.h`, directory D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src\shim)
supply the POSIX APIs these legacy C programs use (`times()`, `sysconf(_SC_CLK_TCK)`,
`sigsetjmp`/`siglongjmp`); the sources themselves were only minimally patched for
C99 VLAs (buckygen) and are otherwise unmodified upstream code.

### 3.2 Kenzo (ECL / Common Lisp)

- ECL runtime already available: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe (ECL 24.5.10); ecl.dll in the env.
- Kenzo 1.1.10 sources compiled via ASDF: `asdf:load-system :kenzo` succeeds.
- For the Sage probe (which calls `(require :kenzo ...)` in the embedded ECL) a monolithic
  fasl was produced: asdf:concatenate-source-op -> patched *CMBN-CONTROL* to be bound at
  compile time -> compile-file to D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\kenzo\kenzo.fasc (1,048,185 bytes).
- env_sage_dev.bat gained one line (marked `[T78 libs-scout]`):
  `set "KENZO_FAS=D:/sn/winports/kenzo/kenzo.fasc"`
  (forward slashes avoid Common-Lisp string escaping issues).

### 3.3 pip packages (aliyun mirror; no pre-existing package was upgraded)

rpy2 3.6.9, rpy2-rinterface 3.6.7, rpy2-robjects 3.6.6,
Mathics3 10.0.1, Mathics3_Scanner 10.0.1,
pint 0.26.2, flexcache 0.3, flexparser 0.4, palettable 3.3.3, Pympler 1.1,
Timed-Threads 2.0.0, tzlocal 5.4.5, chardet 7.7.0.

### 3.4 Sloane / OEIS data

D:\Users\liyi\.sage\db\sloane\sloane-oeis.bz2 (29,426,968 B) and
sloane-names.bz2 (5,779,546 B), installed by
sage.databases.sloane.SloaneEncyclopedia.install_from_gz.

## 4. Remaining absent features — grouping

- **Commercial software (license-only)**: magma, maple, mathematica, matlab — not installable.
- **Inherently 64-bit / POSIX**: 32_bit (false on x86_64 by definition), ptyprocess (POSIX-only; Windows uses pywinpty).
- **Needs a sagelib rebuild / separate compiled SPKG**: brial, rankwidth, sage.libs.linbox, sage.libs.giac, sage_numerical_backends_coin, cplex, gurobi. Library-level downloads exist for cplex/gurobipy, but the Cython backend modules are not in this sagelib build.
- **GAP ABI block (pre-existing)**: gap_package_atlasrep, gap_package_hap.
- **No usable Windows artifact**: flatter (no SPKG/upstream win build), jupymake (needs polymake), regina (no cp312 win wheel, no sdist), khoca (no win wheel, needs msys64 GMP/PARI for its C++ extension), macaulay2 (no native Windows build).
- **Heavy but theoretically reachable (recommended follow-ups)**: csdp (MSVC + OpenBLAS), fricas (conda-forge win-64 unpack), giac (NSIS unpack; blocked by slow upstream download here), octave/scilab (heavy official installers; interactive interface risk).

## 4b. Final re-probe (confirmation evidence)

`T78_verify.py` was run inside the activated environment after all installs (172 s). It
re-instantiates the feature classes from `sage.features.*` and prints
`is_present()` + reason for each of the 33 names. Result (see `T78_verify.json`):

- **True (8)**: benzene, buckygen, kenzo, mathics, plantri, rpy2, rubiks, sloane_database.
- **False (25)**: everything else, with these representative reasons:
  csdp/flatter/fricas/giac "Executable ... not found on PATH"; jupymake/khoca/regina
  "ModuleNotFoundError"; ptyprocess "No module named 'fcntl'"; sage.libs.giac
  "No module named 'sagemath_giac'"; sage.libs.linbox
  "No module named 'sage.rings.finite_rings.element_givaro'"; the commercial interfaces
  and octave/scilab "Interface ... is not functional: [WinError 2]".
- GAP feature probing was excluded from the re-probe because libgap initialisation hangs in
  this native build; the two gap_package_* entries retain the reasons from the existing matrix.

## 5. Limitations / caveats

- rpy2: the Sage feature probe is PythonModule('rpy2') (import only) and now passes, but
  rpy2.robjects still needs an R installation (R_HOME not found on this host).
- mathics: the probe is PythonModule('mathics') (import only) and now passes, but the Sage
  interface (MathicsSession) fails on this environment because the bundled mpmath 1.4.1 is
  incompatible with Mathics3 10.0.1 (AttributeError: module 'mpmath.ctx_mp_python' has no
  attribute 'mpf'). Downgrading mpmath would risk Sage's own symbolic code and was not done.
- kenzo: depends on the KENZO_FAS variable added to env_sage_dev.bat; any process that does
  not activate that script will not see it.
- The capability matrix itself has **not** been regenerated; the lead agent should re-run
  build_capability.py + format_capability.py to confirm the 8 flips.

## 6. Evidence files

| File | Content |
|---|---|
| T78_screen.py / T78_screen.json | PyPI + conda-forge availability screen for all candidate names |
| T78_wheels.py | per-release wheel-tag screen (regina, khoca, rpy2, mathics3, pystemmer) |
| T78_verify.py / T78_verify.json | final re-probe of the 33 features on this host |
| T78_logs/pip_dryrun.txt, T78_logs/pip_install_rpy2_mathics.txt | pip resolution/install logs |
| T78_logs/sloane_install.log | OEIS data install + lookup verification |
| T78_logs/compile3b.bat and compile_bz2.bat | MSVC build scripts for plantri/buckygen/benzene |
| T78_logs/compile_rubiks.bat, T78_logs/compile_opt2.bat | MSVC build script for the six rubiks binaries |
| D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src (directory) | downloaded upstream sources (plantri, buckygen, benzene, rubiks, kenzo, OEIS gz) |
| D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src\shim (directory) | POSIX compatibility shims used for the MSVC builds |
| D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\kenzo\kenzo.fasc | monolithic Kenzo fasl for the embedded ECL |
