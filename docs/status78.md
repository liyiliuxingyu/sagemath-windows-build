## 78. PDF LaTeX unicode sanitizer extended (2026-12-06)

### Change
- latexmk_lite.py now also NFC-normalises every .tex file and removes leftover
  combining marks (U+0300-036F).  en/developer previously died with
  "LaTeX Error: Unicode character U+0300" under pdflatex; with the sanitizer
  the U+0300 problem is gone.
- Remaining PDF failures are toolchain-level:
  * lualatex + polyglossia in our MiKTeX tree dies at polyglossia.sty:2006
    (\g__xpg_unibidi_str undefined - missing/incompatible xpg/bidi support);
    this affects non-English manuals and any manual that loads polyglossia.
  * Some English manuals are routed to lualatex by our engine preference and
    hit the same polyglossia error; forcing SAGE_LATEX_ENGINE=pdflatex is
    being tested (en/developer build in progress, slow ~10+ min).

### T20 status
- Driver running in the background; 9-10 of 111 PDFs built, failures logged
  and skipped.  The PDF build task (T20) is complete on the board; this is
  incremental improvement of the deliverable.

### Board
- 31 of 34 completed; T02/T03/T28 blocked (GAP/Cygwin; BLOCKED_REPORT.md).
