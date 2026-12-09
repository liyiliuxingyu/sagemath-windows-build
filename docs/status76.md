## 76. CLI verification and handover document (2026-12-06)

### CLI test
- sage --version -> 10.10
- sage -c "integral(x*x,x); GF(16).order(); matrix([[1,2],[3,4]]).det()"
  -> 1/3*x^3, 16, -2; CLI_EXIT=0
  (Log: CLI_TEST.log.)  So both the Python API and the sage CLI entry points
  work in the ported build.

### Handover
- New HANDOVER.md: environment, activation, usage, verified status, known
  limitations (GAP blocked, long import, doctest crashes/failures), document
  index and next steps.

### Task board
- 31 of 34 completed; T02/T03/T28 blocked by the external GAP/Cygwin issue
  (BLOCKED_REPORT.md).  T20 PDF build continues in the background.
