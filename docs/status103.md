## 103. Round 3: T52/T53/T54/T55/T57 complete; lrslib added

### T52 documentation PDFs (complete)
- Installed the missing MiKTeX package `hyph-utf8` (mpm); `initexmf --mklangs`
  grew language.dat.lua 188 B -> 13 KB (french etc.).
- babel-french (2026) needs a newer LaTeX kernel; local fallback added to
  `french.ldf`: `\providecommand\IfDocumentMetadataT[1]{}`
  (re-apply script `patch_french_ldf.py`).
- French PDFs built: `fr/tutorial` (658 KB), `fr/a_tour_of_sage`; `fr/faq` is
  not a document name (skipped).
- Plot-enabled PDF verified: `SAGE_DOCS_PLOTS=1` build of `en/constructions`
  contains `\sphinxincludegraphics{{calculus-1}.pdf}` and the PDF is 559 KB.
- Japanese/Chinese PDFs remain impossible with this MiKTeX 24.4 toolchain:
  ja documents require the pLaTeX2e format, which MiKTeX 24.4 does not ship
  (no platex/ptex package); Chinese needs additional CJK classes.  Documented
  as a toolchain limitation.

### T53 GAP dynamic loading assessment (complete)
- The native GAP build has no dynamic module support: no `dynl.c` /
  `LoadDynamicModule` in the compiled sources (77 .c files) and
  `HAVE_DLOPEN` is undefined in build/config.h.
- Pure GAP packages work: `LoadPackage("example"/"smallgrp"/"sonata"/"format")`
  returns true; `TestPackageAvailability("format")` true.
- Compiled-module package fails: `LoadPackage("atlasrep")` ->
  `Error, no support for dynamic loading`.
- Restoring dynamic modules would require porting GAP's dynl.c `LoadLibrary`
  branch and rebuilding GAP (L-sized); left documented.

### T54 linbox/givaro/fflas (complete: scope + blocked)
- conda-forge has givaro/linbox/fflas-ffpack/brial but **no win-64 builds**;
  no local sources either.  A native MSVC port of the whole Givaro ->
  FFLAS-FFPACK -> LinBox C++ template stack is a multi-week L task; not done.
- Affected: matrix_modn_dense_float/double, matrix_rational_sparse,
  element_givaro, hom_finite_field_givaro, pbori, polynomial_zz_pex and the
  corresponding features (recorded in CAPABILITY_MATRIX).

### T55 small libraries (complete)
- **lrslib ported**: fetched the conda-forge win-64 package with
  `conda_fetch.py` (download+unpack allowed), extracted to
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\lrslib`, copied `lrs.exe`/`redund.exe`/`lrsnash.exe`/
  `liblrs.dll` to the env `Library\bin`; feature `lrslib` is now True.
- Other candidates: no win-64 conda packages (rankwidth/flatter/plantri/
  buckygen/benzene/csdp/khoca absent; brial no win-64) and source downloads
  remain restricted, so lrslib is the single low-cost win.

### T57 environment/std build standardisation (complete)
- New `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.md`: activation, validation commands,
  **critical local patch list** (editable-loader import cache, factorization
  retries, NTL libSingular archives + full MSVC link path, GAP Exec, Windows
  doctest fd capture and the PIPE restriction, GP ConPTY/galdata, MiKTeX
  hyph-utf8/french.ldf/polyglossia fixes, GAP dynamic module limitation,
  optional lrslib) and known limitations.
- New `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_verify.bat` runs port.py doctor, verify
  --quick, check_final.py and a doctest sample.  It was executed:
  doctor/verify pass; check_final 29-30/31 (only missing external maxima
  binary fixed failure); `symbolic` once failed with FileNotFoundError in
  `~/.sage/cache/lazy_import_cache.pickle` while another Sage job was running
  - a cache race between concurrent Sage processes; serial re-test passed.
  Rule: do not run heavy Sage jobs concurrently.

### T51 doctest baseline (in progress)
- Batch 1 (`src/sage/misc`, 101 files) running via `run_doctest_baseline.py`;
  past 50 files, 42 ok / 8 failing so far (bindable_class, citation,
  cython(3), edit_module(2), gperftools(3), inline_fortran(3),
  latex_standalone, lazy_import_cache(1)).  Failures to be triaged after the
  batch finishes; per-file logs are in `doctest_baseline_logs/`.
- Capability matrix after lrslib: 139 features, absent 33 (lrslib present).
  The run happened while doctest jobs were active; the 4 feature errors
  (atlasrep/design/polenta GAPError, sage.symbolic AttributeError) should be
  re-checked in a clean run.
