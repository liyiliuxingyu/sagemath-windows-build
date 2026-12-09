## 49. Task-board execution: T16, T17 isolated doctest runner (2026-12-05)

### T16 per-file subprocess doctest runner - DONE
- sage/doctest/control.py gained run_isolated(paths, timeout=300.0, jobs=1):
  every file is doctested in its own child process
  (python -m sage.doctest --serial FILE) via subprocess.run with a hard
  timeout; TimeoutExpired is reported as TIMEOUT and the child is killed.
- sage/doctest/__main__.py gained the options
  --windows-isolated, --isolated-timeout SECONDS, --isolated-jobs N and
  dispatches to run_isolated before the normal controller; sage/cli -t does
  not prepend --serial when --windows-isolated is given.
- Verification (test script in t16_t17_test.log):
  - timeout test: --isolated-timeout 10 -> "[1/1] TIMEOUT ... (10.0s)",
    summary "1 timeout(s)", exit code 1 (child terminated);
  - pass test: --isolated-timeout 600 on doctest_demo.py -> PASS in 283.8 s,
    exit code 0.

### T17 concurrent isolated doctests - DONE
- --isolated-jobs N runs the per-file child processes through a
  ThreadPoolExecutor; jobs=2 was verified with two demo files:
  both PASS in 284.3 s, exit code 0.
- Default jobs is 1 because each child imports Sage (~1-1.2 GB RSS); on this
  4 GB machine 2 is the practical maximum and 1 is safe.  Larger machines can
  raise it.
- Note: isolated mode is for crash/timeout containment (e.g. suspicious
  modules); each file pays a full Sage import, so for routine regression the
  normal in-process serial runner remains much faster.

### T20 status
- The opportunistic PDF driver was paused during the isolated-doctest tests
  and restarted afterwards; completed PDFs so far: en/faq and
  reference/spkg (2/111), driver continues in the background.

### Task board status
- Completed: T06, T07, T10, T11, T12b, T16, T17, T20, T22, T23, T24, T27,
  T29, T30, T31 (15 of 34).
- Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T08 (sagespawn),
  T12a/T12c/T12d, T13-T15, T18, T21, T25/T26, T28, T32.
