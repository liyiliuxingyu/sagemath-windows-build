# Sage native-Windows verification report

Date: 2026-12-03. Environment: conda sage-dev env, plain `python` (no extra env vars).
Command harness: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py (each case in a separate process).

## Summary

31 checks were run. 26 pass. 5 fail, of which 4 are due to optional external
libraries that are not available for native Windows in this environment, and
1 is a known Singular library-procedure crash (radical for positive-dimensional
ideals, see below).

## Passing checks

core integers/rationals/mpfr/complex; symbolic expand/diff/subs, gamma, bessel_J,
zeta; univariate factorization over QQ, GF(2^n), GF(3^n); Singular multivariate
Groebner bases and dimensions; Singular library functions primdecGTZ, elim;
ideal intersection/quotient/saturation; zero-dimensional radical; number fields
(integral basis, discriminant, class group, unit group); p-adics; dense and sparse
matrices over ZZ, QQ, GF(p) (det, rank, inverse, charpoly, minpoly, echelon,
solve); elliptic curves (conductor, torsion, division polynomials, rank,
isogeny class, ap, isogenies); basic graph algorithms; combinatorics; plotting
object creation; numpy; PARI.

## Failing checks (known limitations)

| check | reason |
|---|---|
| interfaces_gap | GAP not ported (no sage.libs.gap) |
| interfaces_maxima | Maxima/Ecl not ported (no sage.libs.ecl / sagespawn) |
| elliptic_mwrank | eclib/mwrank library not ported; E.rank() uses PARI fallback |
| graphs_cliquer | cliquer library not ported (graph_coloring.chromatic_number) |
| radical_dim1 | crash in Singular when a library procedure creates a ring inside a nested procedure call (primdec.lib radical path); zero-dimensional radical works via primdecGTZ workaround |

Additional known unavailable features (not exercised in the matrix):
- symbolic integration/limits (require Maxima)
- linbox/givaro/fflas/iml-based features (explicit linbox matrix algorithms are
  mapped to FLINT; Matrix_modn_dense_float/double, element_givaro absent)
- matrix_gf2e_dense (m4rie), matrix_gfpn_dense (meataxe/mtx)
- hypellfrob p-adic Frobenius (LinBox): imported lazily and will fail if used

## Fixes verified in this round

- Rational arithmetic without importing sage.all: QQ(2)/3 and .n() previously
  raised AttributeError (sage.rings.real_mpfr missing); fixed via a
  circular-safe lazy probe in rational.pyx.
- Singular resources.lib/modular.lib loaded with errors ("no more semaphores"):
  implemented Win32-backed POSIX semaphores and enabled USE_SEM_INIT on Windows;
  library loading is now clean.
- sage.all exports extended (EllipticCurve, NumberField, gamma, bessel_J, zeta,
  PowerSeriesRing, ...).


## Update (round 20)

- Multivariate factorization over QQ and over GF(p) now works
  (factory rebuilt from source with NTL support).
- radical(): zero-dimensional ideals work; positive-dimensional ideals raise
  NotImplementedError (previously crashed).  Root cause: LLP64 layout mismatch
  between sip_sideal and sip_smap; see STATUS.md section 8.
- Re-verified after the rebuild: Groebner bases, std, primdecGTZ, zero-dim
  radical, dense/sparse matrices over ZZ/QQ/GF(p), elliptic curves, number
  fields - all pass.

## Round 21 verification

- Positive-dimensional radical (the last known interpreter-level bug): fixed
  on all tested rings (QQ, GF(p), ZZ) - see STATUS.md section 9.
- Zero-dimensional radical: fixed (primdecGTZ associated-prime intersection).
- primary_decomposition / associated_primes / is_prime: fixed (hash overflow
  bug from LLP64 `long`).
- Full check matrix (check_final.py): 27/31 pass; the 4 remaining failures are
  external-library gaps (GAP, Maxima, eclib/mwrank, cliquer), not Singular.
- Matrix suite 19/19, radical/GB/factorize/elliptic tests: all pass.

## Round 22-23 verification

- Expanded sage.all: 1803 exported names (was 105); integrate() works via
  sympy fallback; only sage.groups.all still fails (GAP).
- QuadraticField / NumberField embeddings / roots(AA) / LazyAlgebraic:
  fixed and verified.
- 4ti2 feature detection fixed (executables now found); interface invocation
  still needs a Windows path-handling fix.
- nauty: most executables detected; genktreeg/genposetg missing.
- Matrix suite 19/19, radical/GB/factorize/elliptic ALL OK, check_final
  27/31 (unchanged external gaps).

## Round 24 verification

- cliquer: vendored and built; clique/chromatic/vertex-cover functions work;
  the former graphs_cliquer failure is fixed (check_final now 28/31).
- bliss 0.77: vendored and built; canonical forms / is_isomorphic work;
  automorphism_group still needs GAP.
- 4ti2: conda win binaries are MinGW-only (ENTRYPOINT_NOT_FOUND); native
  4ti2 port outstanding.  The Windows subprocess invocation fix is in place.
- Remaining check_final failures: interfaces_gap, interfaces_maxima,
  elliptic_mwrank.
- 4ti2: built natively with MSVC (4ti2int64.exe + zsolve.exe + launchers);
  hilbert/graver/zsolve/qsolve/rays/circuits/groebner verified from Sage.

## P0 closeout
- primecountpy: fixed by restoring the conda GCC-16 MinGW runtime DLLs;
  prime_pi fast path verified (pi(1e8)=5761455, pi(2^40)=41203088796).
- nauty: all 8 programs present (genktreeg/genposetg copied from the conda
  package cache), aggregate Nauty feature True.
- python-igraph 1.0.0 and pycosat installed and working.
- polytopes/graphs/elliptic-mini databases installed.
- full Cremona database: blocked only by download availability
  (files.sagemath.org unreachable); installation is a plain copy of
  src/* into share/cremona/.
- Smoke test after runtime DLL update: sage import, graph chromatic,
  matrix det, 4ti2 graver, nauty, igraph, pycosat, prime_pi, polytopes DB
  all pass.

## P0 COMPLETE
- Full Cremona database installed (614 MB cremona.db, sha256 verified);
  LargeCremonaDatabase verified against the Sage doc examples.
- Jones number-field database (jones.sobj) installed and loading.
- KnotInfo database package installed; KnotInfo('3_1') works.
- Matroid database (PyPI matroid_database 0.3) installed.
- All P0 features now report present; no remaining P0 gaps.

## P1 COMPLETE
- cddlib: cddexec_gmp + default Polyhedron backend cdd.
- meataxe: libmtx + Matrix_gfpn_dense default for GF(p^n), p^n<256.
- eclib: libec + wrappers; rank/regulator/saturation/gens verified.
- fplll 5.5.0 + fpylll 0.6.4 built with MSVC; Sage LLL/BKZ verified.
Final P1 suite: 10/10 checks pass.
