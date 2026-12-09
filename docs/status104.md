## 104. Round 4: capability matrix clean, doctest driver hardened, batch 2

### Feature probes fixed (capability matrix now clean)
- `sage/features/gap.py`: `LoadPackage(...)` may raise `GAPError` on this
  port (e.g. when a package needs dynamic modules); the probe now catches
  the exception and reports the package as absent instead of producing an
  error entry.
- `build_capability.py`: import `sage.all` before probing so that lazy module
  attributes (`sage.functions.log` used by the `sage.symbolic` JoinFeature)
  exist; the previous `AttributeError` error entry is gone.
- Regenerated matrix: **139 features, present 105, absent 34, errors 0**
  (`gap_package_design`/`gap_package_polenta` now count as present; atlasrep
  and hap remain absent because they need dynamic modules).
- `CAPABILITY_MATRIX.md` regenerated.

### Doctest baseline driver hardening
- `run_doctest_baseline.py` now uses `Popen` + `taskkill /F /T` for the
  per-file timeout.  `subprocess.run(timeout=...)` did not terminate the
  doctest process tree; a hung `category_object.pyx` run kept the batch
  blocked.  Re-running that file alone passed in 30 s (161 tests), so the
  hang was transient/environmental.
- Batch 2 (`src/sage/structure`, 39 files) restarted with the fixed driver.

### Notes
- `T18_REGRESSION_auto.md` contains the per-file results; batch 1
  (src/sage/misc) = 85 ok / 17 failed, all failures triaged as Windows/POSIX
  compatibility, optional external tools or feature gating (STATUS 103).
- Concurrency warning confirmed again: run heavy Sage jobs serially (a shared
  `~/.sage/cache/lazy_import_cache.pickle` can race).
