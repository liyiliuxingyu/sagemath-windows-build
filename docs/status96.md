## 96. Task board T33+ round 2: 44/50 done (2026-12-06, goal round 2)

### Completed tasks in this round
- **T37 Cygwin 残留扫描**: all 563 built `.pyd` files scanned with
  dumpbin: **0 cygwin/msys dependencies**.  Only 34 distinct DLL dependencies
  (python312, vcruntime, UCRT API sets, libgmp-10 x169, flint-23 x42,
  libmpfr-6 x24, libpari x13, gsl-25 x12, libsingular x10, libgap x4, ...).
  Scripts: scan_cygwin_deps.py, cygwin_scan.json/log.
- **T38 gap.exe lifecycle**: quit/EOF/empty/error/double-quit all rc=0, no
  0xC0000005/0xC0000409; pexpect Gap quit/restart works
  (`Gap()('1+1')=2`, quit, new `Gap()('2+2')=4`).  Startup with `-A` clean;
  without `-A` the default orb package init errors because dynamic loading is
  disabled (documented).
- **T35 doctest regression finished** (T18 core, proper env):
  cachefunc 856 tests pass, functional 426 pass, lazy_attribute pass,
  rational 581 pass, integer_ring 227 pass, rational_field pass (standalone).
  Fixes: MSVC env requirement documented; cython() output redirection;
  CachedFunction doc newline; FileCache separators; use_fork serial fallback;
  integer_mod multiplicative_order pre-check (cypari2 SystemError);
  NumPy 2 Windows int64 array interface ('=i8').  Intermittent ECL abort seen
  once in a combined run (rational_field alone passes).
- **T40** matrix variants: `padic_relaxed_element` built and importable;
  `matrix_modn_dense_float/double` and `matrix_rational_sparse` require
  linbox/givaro/fflas (not ported) and stay excluded; additionally
  `matrix_cyclo_dense` no longer imports `sage.matrix.misc`, so
  `sage.modular`/`ModularSymbols(1,12)` now work (dimension 3).
- **T41**: polynomial_zz_pex requires Givaro (element_givaro cimports),
  rankwidth requires the rankwidth library; both are infeasible without the
  corresponding library ports (recorded).
- **T42 Givaro/pbori**: `sage.libs.linbox` feature correctly absent; finite
  field fallbacks work: GF(9), GF(256), GF(5)[x] factorisation all correct.
- **T43 capability matrix regenerated**: 139 features, present 100, absent 37,
  probe errors 2; CAPABILITY_MATRIX.md rewritten.
- **T45 sage CLI**: smoke-tested `sage -pip --version` (pip 26.2.2),
  `sage -sh echo ...`, `sage --package list` (30 packages),
  `sage --docbuild --help`; all compatibility commands are wired in
  src/sage/cli/__init__.py.

### Running / remaining
- T44: full PDF batch for all 115 manuals started in the background
  (run_docs_pdf_batch.bat -> docs_pdf_batch_all.log).
- T36 (GAP Exec/subprocess), T46 (final verification), T47 (optional
  libraries), T48 (libSingular multivariate factorisation) remain.
- Task board: 44/50 complete.
