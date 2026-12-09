## 61. T18 doctest framework: Windows output-capture patch (2026-12-06)

### SageSpoofInOut Windows branch (forker.py)
- Root cause of the batch failures: SageSpoofInOut implemented stdout/stderr
  capture with os.dup()/os.dup2() on file descriptors.  On Windows this is
  fragile: as soon as a doctest raises, the duped stream can end up closed and
  the framework dies with "ValueError: I/O operation on closed file" in
  stop_spoofing/getvalue, marking the whole invocation (19 files) as failed.
- Patch (purely in forker.py, no rebuild needed):
  - __init__: on win32 do not dup the console streams; keep real_stdin/out/err
    references to the original sys streams and create an io.StringIO capture
    buffer;
  - start_spoofing: save sys.stdout/sys.stderr and redirect them to the
    StringIO;
  - stop_spoofing: tolerate already-closed streams (ValueError/OSError are
    swallowed) and restore the saved streams;
  - getvalue: return the new text since the last read (str, newline-terminated
    like the POSIX implementation);
  - __del__: do not close the real console streams on win32.
- Effect: batched doctests no longer crash immediately.  In a 4-file batch,
  flatten.py still passes ([15 tests, 1.48s wall]) and cachefunc.py runs for
  about 30 seconds before failing (instead of 0.7s).  A single-file run of
  flatten.py is clean and reports "All tests passed!".

### Remaining T18 issues (next steps)
- prandom.py reports "NotImplementedError in doctesting framework": the
  traceback needs to be inspected; likely some test uses an API that is not
  implemented on Windows (e.g. os.fork-dependent random state setup).
- cachefunc.py's cython() example still fails to compile (which then leaves
  Q undefined); after the framework ValueError is gone from that path, those
  examples need either a working MSVC Cython compile or a platform skip.
- Once those two are addressed, run the full 19-file core batch and produce
  the pass/fail classification file for T18.

### T20
- The PDF driver kept running during this work (latest chunk finished rc=0,
  ca/intro MISSING, progress 2/111).

### Task board
- Completed: 26 of 34.  Remaining: T01/T02/T03 (GAP), T05 (in progress),
  T09, T18 (in progress), T28, T32.
