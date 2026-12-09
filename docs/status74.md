## 74. Port tooling verification (port.py doctor / verify) (2026-12-06)

### port.py checks (T26 tooling)
- python port.py doctor -> all checks OK (python, sage src, build dir, cl/MSVC,
  ninja, meson, ecm.exe, dot.exe, pdflatex.exe); DOCTOR_EXIT=0.
- python port.py verify --quick -> Sage 10.10; libhomfly: True; coxeter3:
  True; VERIFY_EXIT=0.
  Logs: PORT_DOCTOR.log, PORT_VERIFY_QUICK.log.

### T20 PDF build progress
- Driver still running: 7 of 111 PDFs built, failures skipped so far:
  de/tutorial, en/constructions (build rc=0 but no PDF produced - to be
  investigated if time permits).
- pdf/pdf_all.log keeps being appended.

### Consistency check
- All key deliverable documents exist: FINAL_REPORT.md, CAPABILITY_MATRIX.md,
  T18_REGRESSION.md, BLOCKED_REPORT.md, T05_MAXIMA_LIB.md, T01_GAP_PLAN.md,
  T09_CONPTY.md, FINAL_VERIFY.log, PORT_DOCTOR.log, PORT_VERIFY_QUICK.log.
- Task board: 31/34 completed; T02/T03/T28 blocked (BLOCKED_REPORT.md).

### Remaining work
- Only the GAP-based tasks T02/T03/T28 remain; the blocker (MSYS2/Cygwin
  libgap ABI) is external and documented.  T20 PDF building continues.
