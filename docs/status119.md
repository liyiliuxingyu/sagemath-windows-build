## 119. Round 3: T84 regression done (ok 218), T81 expected list reduced, T71 mostly fixed

### Regression rerun (T84, tag t71fix, timeout 300) - final state
| metric | before T59 close | now |
|---|---|---|
| ok | 196 | **218** |
| expected (state) | 22 | 15 (JSON: 21) |
| crash 0xC0000409 (stack) | 19 | **2** |
| crash 0xC0000005 (AV) | 13 | 10 |
| timeout | 4 | 7 |
| aborted (rc=3) | 7 | 7 |
| test failures | 21 | 23 |

- Files fixed by the gftables / GF(2^e) / m4rie / T81 work include:
  function_field/place, differential, function_field_rational, ideal,
  jacobian_base, matrix/echelon_matrix, bindable_class, edit_module,
  lazy_import_cache, misc_c, nested_class, package_dir, factorint_pari,
  coerce_actions, dynamic_class, sage_object.
- Capability matrix rebuilt: **139 features / present 114 / absent 25 /
  errors 0** (the 8 new features from T78 are confirmed).

### T81 - expected list convergence
- doctest_baseline_expected.json reduced from 31 to **21 entries** by fixing
  10 files with real (port-level) patches:
  - sageinspect: `_normfile` normalization, embedded-position/signature path
    and line-separator fixes, `sage_getfile_relative` case-insensitive prefix
    match;
  - edit_module: regex escaping + replacement callback + forward slashes;
  - package_dir / lazy_import_cache / temporary_file doctests: platform-neutral
    path handling / skipped POSIX-permission examples;
  - sage_object: tmp_filename(ext=...) (also avoids a separate symbolic
    pickling Windows bug);
  - coerce_actions / factorint_pari / misc_c: cysignals / LLP64-long
    platform expectations;
  - rpy2 feature now requires the R executable (so its optional doctests are
    skipped when R is absent).
- Remaining expected entries have precise reasons (givaro modules,
  sageinspect docstring embedding, temporary_file Windows file-lock
  semantics, randstate sub-Sage expect session, sage_ostools POSIX programs,
  polynomial_zmod_flint/element_pari_ffelt large-modulus limitation).

### T71 - stack-overflow crashes mostly fixed
- 0xC0000409 crashes dropped from 19 files to 2 (bernoulli_mod_p.pyx,
  fraction_field_element.pyx); the remaining two are documented residual
  defects.  Function-field files now pass or report ordinary test failures
  instead of crashing.

### T74 - timeout triage started
- The 7 remaining timeout files are being re-run with a 900 s budget (tag
  t74); results will classify them as machine-time or real failures.
