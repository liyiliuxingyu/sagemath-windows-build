# Known limitations of the native-Windows Sage 10.10 port

English original.  Chinese translation: [LIMITATIONS.zh-CN.md](LIMITATIONS.zh-CN.md).

Status legend: OPEN (work remains), MITIGATED (workaround in place),
NOT PLANNED (external dependency / out of scope).

## A. Current defects / open work

| # | Limitation | Status | Impact / next work |
|---|---|---|---|
| 1 | factory multivariate factorization over QQ is nondeterministic (same input fails in ~70-80% of calls) | MITIGATED | bounded retries (24) in `multi_polynomial_libsingular.factor()` and `SingularElement.factorize()`; true fix tracked by T60 |
| 2 | 22 known doctest failures in the baseline (Windows I/O/paths, POSIX tools, optional tools, pre-existing normalization) | OPEN | tracked by T58; per-file logs in `doctest_baseline_logs/` |
| 3 | doctest baseline covers only `src/sage/misc` and `src/sage/structure` so far | OPEN | T59 continues in batch3 (rings) and remaining directories |
| 4 | `interfaces_maxima` cannot run: external `maxima` binary absent | OPEN/MITIGATED | `maxima_lib` works; T61 either installs the binary or marks expected-fail |
| 5 | univariate ZZ factor output shows unit `-5` instead of `(-1)*5` for `-5*(x-3)*(x-2)` | OPEN | pre-existing normalization difference; needs investigation (T58) |
| 6 | `parent.K.list()` ordering differs from upstream expectation | OPEN | ordering difference; T58 to decide fix or expected annotation |

## B. Missing capabilities (port effort required)

| # | Limitation | Impact |
|---|---|---|
| 7 | GAP dynamic modules unsupported (no dynl.c / HAVE_DLOPEN) | gap_package_atlasrep/hap and other compiled GAP packages unavailable; pure GAP packages work (T62) |
| 8 | linbox/givaro/fflas not ported | 7 Cython modules + features missing: matrix_modn_dense_float/double, matrix_rational_sparse, element_givaro, hom_finite_field_givaro, pbori, polynomial_zz_pex, sage.libs.linbox (T63) |
| 9 | small optional libraries/data not available | brial, csdp, flatter, plantri, buckygen, benzene, rankwidth, sloane_database, regina, snappy, kenzo, khoca, jupymake, sage.libs.giac, sage_numerical_backends_coin, rubiks (T65) |
| 10 | Japanese/Chinese documentation PDFs | need pLaTeX2e/CJK engines not shipped by MiKTeX 24.4 (T64) |
| 11 | not all manuals built with plots | only `en/constructions` verified with `SAGE_DOCS_PLOTS=1` (T64) |

## C. Not planned (external dependencies / by design)

| # | Limitation | Reason |
|---|---|---|
| 12 | magma, maple, mathematica, matlab, octave, scilab, macaulay2, mathics, fricas, giac, rpy2, gurobi, cplex | external commercial/programs/licenses |
| 13 | 32_bit feature | this port is 64-bit only |
| 14 | ptyprocess | POSIX-only; the port uses pywinpty/ConPTY instead |
| 15 | GAP interrupt (`gap.interrupt()` no-op) | native Windows signal/ConPTY limitation; doctests marked `# not tested` |
| 16 | Cygwin/MSYS2/WSL dependencies | intentionally none |

## D. Environment caveats (not product limitations)

- editable-loader cache patch must be re-applied after editable-hook reinstall (`patch_editable_loader.py`).
- Do not restore `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\link.exe`.
- Run heavy Sage jobs serially (shared `~/.sage/cache`).
- Doctest runner must redirect to files, not PIPE.


## E. Expected-failure normalisation (not a defect)

Doctest files that fail only because of native-Windows/POSIX or optional-tool
differences are recorded in doctest_baseline_expected.json (reason per file)
and reported as expected. check_final.py similarly treats interfaces_maxima as
expected (no external maxima binary). This keeps the baseline meaningful:
22 expected doctest files and 1 expected check at the time of writing; no
silent failures.



### Update (T60): factory nondeterminism resolved in Sage-level factorization

The nondeterministic factory factorization is now handled by deterministic
factoryseed() seeding and a FLINT fmpq_mpoly_factor fallback inside factor().
The same input always produces the same factorization, and factory's own
algorithm failures for some bivariate inputs are covered by the FLINT
fallback. The Singular interface factorize() also uses deterministic seeding
(no FLINT fallback there yet).



### Update (T62): GAP dynamic loading infrastructure added

Windows LoadLibrary-based dynamic module loading is now implemented in GAP;
a compiled test module loads successfully.  Compiled GAP packages are still
limited because the shipped Windows GAP runtime contains Cygwin-built module
binaries; per-package MSVC rebuilds are needed (an orb rebuild attempt
crashed and was rolled back).



### Update (T64): Japanese and Chinese PDFs now build

The ports now build Japanese (upLaTeX + dvipdfmx) and Chinese (XeLaTeX/xeCJK +
gnu-freefont) PDF manuals with the bundled TinyTeX installation; see
ENVIRONMENT.md for the toolchain.  Building all manuals with plot directives
is still a machine-time intensive optional step.



### Update (T72/T85): 32-bit limb limit for large moduli / characteristics

On native Windows the C unsigned long is 32 bits (LLP64).  The FLINT-based
univariate polynomial ring over Z/nZ stores the modulus in a cdef unsigned
long, so the FLINT path only supports moduli below 2^32; larger moduli fall
back to the NTL implementation, whose large-modulus ZZ_p path crashes in this
build's NTL library.  Consequently polynomial rings and finite fields with
large characteristic (for example GF((2^128+51)^2) used by some pari_ffelt
doctests) are not supported on this port; this is recorded in
doctest_baseline_expected.json for the affected files.  Small-characteristic
use (e.g. GF(p^2) for p < 2^32) works.

### Update (T78): optional libraries added

benzene, buckygen, plantri, rubiks (MSVC builds of upstream sources), the
Sloane OEIS database files, rpy2, Mathics3 and kenzo were installed and their
feature probes report present; see T78_OPTIONAL_LIBS.md for the full table and
caveats.



### Update (T82): m4rie-based GF(2^e) matrices - final ABI conclusion

The vendored m4rie sources were upgraded to Sage's expected m4rie 20250128
release and recompiled, but rank/multiplication/echelon_form on
Matrix_gf2e_dense still crash with 0xC0000005.  m4ri_init(), symbol/data-import
checks and a version swap were all ruled out; the remaining incompatibility is
between the MSVC-compiled m4rie code and the conda-forge MinGW-built m4ri DLL
(ABI/CRT/data-symbol handling).  The port therefore keeps the generic dense
matrix implementation for GF(2^e) by default (SAGE_ENABLE_GF2E_DENSE=1 opts
back in); functionality is correct, only performance differs.



### Update (T86): Givaro core library integrated

The Givaro 4.2.0 core library built natively in T76 is now linked into Sage:
element_givaro and hom_finite_field_givaro build, and GF(p^n,
implementation='givaro') works.  The givaro doctest files pass.  FFLAS-FFPACK
and LinBox remain unbuilt (matrix code continues to use the FLINT
implementations, sage.libs.linbox is still absent).



### Update (T87): remaining stack-overflow crashes fixed

The last two 0xC0000409 doctest crashes are fixed: bernoulli_mod_p now uses a
FLINT polynomial ring instead of the unstable NTL ZZ_pX wrapper, and
multivariate gcd over QQ/ZZ falls back to FLINT (fmpq_mpoly/fmpz_mpoly) when
singclap_gcd aborts.  The crash-stack category is now empty.  NTL ZZ_pX
coefficient assignment remains unusable on this build (still visible in
multi_polynomial_libsingular's expected doctests).



### Update (T89): compiled GAP package modules

The MSVC-built gauss kernel extension loads but its compiled C function crashes
(kernel-macro/kernel-DLL mismatch with the official Windows GAP kernel).
The module is archived and the Gauss package runs through its own pure-GAP
fallback (LoadPackage works; core sparse-matrix operations verified).  Other
compiled GAP packages (orb used by atlasrep) remain unavailable for the same
reason; deepthought/hap also need external executables.



### Update (T90): portable bundle verification

The launcher resolves relocated trees correctly from a new bundle root
(junctions) and the new portable/verify_bundle.bat integrates gftables checks
and ci_check (RESULT: PASS).  A real Sage launch from the moved root is
currently blocked by a GAP/libgap import crash (0xC0000005) that also occurs
in the developer checkout; this is tracked as task T91.  The core CI remains
PASS.

