## 79. Final task-board snapshot and PDF progress (2026-12-06)

### Task board snapshot
TASK_BOARD_FINAL.md was generated from the live board: 34 tasks,
31 completed, 3 open (T02/T03/T28).  T02/T03/T28 share the same external
blocker (GAP MSYS2/Cygwin libgap ABI); see BLOCKED_REPORT.md.

### T20 PDF progress
- Driver running with SAGE_LATEX_ENGINE=pdflatex and the extended LaTeX
  sanitizer: 13/111 manuals built in this run (14 PDF files on disk including
  earlier builds); two failures skipped/retried (de/tutorial remains blocked
  by the MiKTeX polyglossia/bidi mismatch; en/developer now builds).
- The driver keeps appending to docs_build/pdf_all.log and skips failures.

### Remaining
- T02/T03/T28 only; no local work can resolve them (need a native MSVC libgap,
  a gap.exe subprocess interface, or a Cygwin-hosted Sage).
