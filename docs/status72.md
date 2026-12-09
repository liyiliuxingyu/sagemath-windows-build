## 72. T18 batch 3, T20 driver repaired, blocked report (2026-12-06)

### T18 regression - batch 3 (remaining five core files)
Run individually with sage -t --serial:
- matrix0.pyx: 944 tests, 30 failures
- matrix_space.py: 394 tests, 32 failures
- element.pyx: 402 tests, 14 failures
- parent.pyx: 257 tests, 4 failures
- integer_mod_ring.py: CRASH 0xC0000005 (even when run alone; documented as a
  known crash for the doctest runner).
Batch 3 total: 1997 tests / 80 failures.  T18_REGRESSION.md was extended;
cumulative across batches 1-3: 6229 tests / 144 failures.

### T20 PDF driver repaired
- Root cause of the "0 docs" log lines: the driver dropped the "pdf" argument
  when invoking build_docs_batch.py (a patching mistake), so the batch script
  treated the manual name as the format.
- Output PDF filenames are document titles (e.g. ca/intro ->
  TutorialdeSage.pdf), so the driver's pdf_path() also mis-detected built
  files; it now searches for any *.pdf below each manual's directory.
- The driver is running again and makes real progress
  (4/111 built, 0 failed at the time of writing; about 4 minutes per manual).

### BLOCKED_REPORT.md
- New document summarising the T02/T03/T28 blocker: libgap.dll depends on
  cygwin1.dll (dumpbin), GAP_Initialize spins in native Python, the .pyd build
  artifacts are backed up, and possible future work is listed (native MSVC
  libgap build, gap.exe subprocess interface for Sage's gap interface, or a
  Cygwin-hosted Sage).

### Task board
- 31 of 34 completed. Remaining T02/T03 (blocked), T28 (depends on T02).
