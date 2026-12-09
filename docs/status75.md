## 75. LaTeX box-drawing sanitizer for the PDF build (2026-12-06)

### What was fixed
- de/tutorial and en/constructions failed with "LaTeX Error: Unicode character
  U+250C" (box-drawing characters in tutorial console output; pdflatex has no
  font/glyph support).
- latexmk_lite.py (our MiKTeX-based latexmk replacement) now sanitizes all
  .tex files before running the engine: every character in U+2500..U+257F is
  replaced with a readable ASCII approximation (-, |, +, =).  This unblocks
  manuals that contain ASCII-art console output.
- Verified: the sanitizer runs ("sanitized box-drawing characters in
  SageTutorial-de.tex"), but de/tutorial still fails later: lualatex dies in
  polyglossia.sty:2006 (\g__xpg_unibidi_str undefined) - a MiKTeX
  polyglossia/bidi version mismatch for German (polyglossia) documents.
  This is a toolchain issue for non-English manuals; English manuals build.
- T20 PDF driver restarted with the sanitizer; it retries the previously
  failed manuals (when they still fail they are marked failed and skipped).
  PDF count: 8 of 111 at the time of writing.

### Task board
- 31 of 34 completed.  Remaining T02/T03/T28 blocked as documented
  (BLOCKED_REPORT.md).
