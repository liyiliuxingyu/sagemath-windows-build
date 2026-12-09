# Unfinished work list (native-Windows Sage 10.10 port)

English original. Chinese translation: [UNFINISHED_LIST.zh-CN.md](UNFINISHED_LIST.zh-CN.md).

Generated: 2026-12-08 09:28:52 (task board: 72/72 complete; this list is the residual work that was deliberately left unfinished and documented, not hidden).

## P0 - crashes / hangs (highest impact, correctness)

### 1. Stack overflow crashes (0xC0000409): 19 files

- sage/rings/bernoulli_mod_p.pyx
- sage/rings/fraction_field_element.pyx
- sage/rings/function_field/derivations_polymod.py
- sage/rings/function_field/differential.py
- sage/rings/function_field/divisor.py
- sage/rings/function_field/function_field.py
- sage/rings/function_field/function_field_polymod.py
- sage/rings/function_field/function_field_rational.py
- sage/rings/function_field/ideal.py
- sage/rings/function_field/ideal_polymod.py
- sage/rings/function_field/jacobian_base.py
- sage/rings/function_field/jacobian_hess.py
- sage/rings/function_field/jacobian_khuri_makdisi.py
- sage/rings/function_field/jacobian_unique_hess.py
- sage/rings/function_field/khuri_makdisi.pyx
- sage/rings/function_field/maps.py
- sage/rings/function_field/place.py
- sage/rings/function_field/place_polymod.py
- sage/rings/function_field/riemann_roch.pyx

Symptoms: doctest process dies with STATUS_STACK_BUFFER_OVERRUN; mostly function-field and drinfeld-module tests. Likely deep recursion in these code paths (or an over-small stack); needs per-file triage with a debugger / larger stack first.

### 2. Access violations (0xC0000005): 13 files

- sage/matrix/echelon_matrix.pyx
- sage/rings/finite_rings/element_base.pyx
- sage/rings/finite_rings/element_pari_ffelt.pyx
- sage/rings/finite_rings/finite_field_base.pyx
- sage/rings/finite_rings/finite_field_pari_ffelt.py
- sage/rings/finite_rings/integer_mod_ring.py
- sage/rings/function_field/drinfeld_modules/action.py
- sage/rings/function_field/drinfeld_modules/anderson_motive.py
- sage/rings/function_field/drinfeld_modules/carlitz_module.py
- sage/rings/function_field/drinfeld_modules/homset.py
- sage/rings/function_field/drinfeld_modules/morphism.py
- sage/rings/function_field/element.pyx
- sage/rings/function_field/extensions.py

Concentrated in PARI-backed finite-field modules and a few drinfeld modules; likely ABI/lifetime issue in the PARI wrapping or a missing null check.

### 3. Aborted (rc=3, no full summary): 7 files

- sage/matrix/matrix2.pyx
- sage/rings/complex_double.pyx
- sage/rings/complex_mpc.pyx
- sage/rings/complex_mpfr.pyx
- sage/rings/function_field/drinfeld_modules/drinfeld_module.py
- sage/rings/function_field/drinfeld_modules/drinfeld_module_finite.py
- sage/rings/invariants/invariant_theory.py

The process exited before printing the doctest summary; complex_double/mpc/mpfr are the numeric backends, the rest are matrix/drinfeld/invariant tests.

### 4. Timeouts at 900 s: 4 files

- sage/matrix/matrix_cyclo_dense.pyx
- sage/rings/asymptotic/asymptotics_multivariate_generating_functions.py
- sage/rings/finite_rings/integer_mod.pyx
- sage/rings/fraction_field.py

Heavy symbolic computations that exceed the 900 s per-file budget on this machine; may pass with a larger timeout or after optimisation.

## P1 - doctest assertion failures (numeric/format differences): 21 files

- sage/matrix/args.pyx
- sage/matrix/constructor.pyx
- sage/matrix/matrix0.pyx
- sage/matrix/matrix1.pyx
- sage/rings/algebraic_closure_finite_field.py
- sage/rings/complex_arb.pyx
- sage/rings/factorint_pari.pyx
- sage/rings/finite_rings/element_givaro.pyx
- sage/rings/finite_rings/finite_field_constructor.py
- sage/rings/finite_rings/finite_field_givaro.py
- sage/rings/finite_rings/finite_field_ntl_gf2e.py
- sage/rings/finite_rings/hom_finite_field.pyx
- sage/rings/finite_rings/hom_finite_field_givaro.pyx
- sage/rings/finite_rings/homset.py
- sage/rings/finite_rings/residue_field.pyx
- sage/rings/finite_rings/residue_field_givaro.pyx
- sage/rings/function_field/derivations.py
- sage/rings/function_field/order_polymod.py
- sage/rings/function_field/place_rational.py
- sage/rings/infinity.py
- sage/rings/integer.pyx

Small differences (PARI precision, hash values, finite-field order checks, unit/content normalisation). The givaro entries would disappear once givaro is built.

## P2 - missing optional features/libraries: 33 features

### Linear algebra (not portable in scope, see LINBOX_PORT_ASSESSMENT.md)

sage.libs.linbox

### GAP compiled packages (dynamic-loading infra done; Cygwin .so cannot load)

gap_package_atlasrep, gap_package_hap

### Numerical / MIP backends

cplex, gurobi, sage_numerical_backends_coin, csdp

### Optional math libraries/tools

brial, flatter, giac, sage.libs.giac, fricas, regina, kenzo, khoca, jupymake, plantri, buckygen, benzene, rankwidth, rubiks, sloane_database, mathics

### Proprietary / commercial software

magma, matlab, mathematica, maple, macaulay2, octave, scilab

### POSIX-only Python modules

ptyprocess

### Not applicable / by design

32_bit, rpy2

## P3 - documentation / packaging follow-ups

- Full plot-enabled rebuild of every manual (SAGE_DOCS_PLOTS=1) was verified on representative manuals (en/constructions) and the ja/zh tutorials; the complete all-manual plot rebuild is machine-time intensive and not done.
- Packaging: only the assessment and portable_sage.bat exist; there is no relocatable bundle or installer (see PACKAGING_ASSESSMENT.md).
- Compiled GAP package modules need per-package MSVC rebuilds; an orb rebuild attempt crashed (0xC0000005) and was rolled back (see STATUS section 109).

## P4 - normalised expected failures (28 files, reasons documented)

These are the 22 original known failures plus the batch3 additions; they are recorded in doctest_baseline_expected.json and do not fail check_final. They remain unfixed: POSIX-only modules (resource, cysignals.alarm), missing optional libraries (givaro, maxima binary), Windows path/hash/ABI differences. Reasons are in the JSON file and in STATUS/ENVIRONMENT/LIMITATIONS.

## Suggested order

1. Stack overflows and access violations (P0): reproduce one file each with a debugger; they explain 32 of the 64 non-expected failures.
2. Aborted complex_* backends (P0): run standalone and capture the exit path.
3. Timeouts (P0/P1): re-run with a larger timeout to see whether they are real failures or only machine-time.
4. Givaro-based failures (P1): start the Givaro-only MSVC port per LINBOX_PORT_ASSESSMENT.md.
5. Plot-enabled docs rebuild and relocatable packaging (P3).
