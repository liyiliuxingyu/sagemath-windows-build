## 111. Round 6: Japanese and Chinese PDF manuals built (T64)

### Toolchain additions
- TinyTeX 1 installed at `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tinytex`; tlmgr installed
  platex, uplatex, jsclasses, collection-langjapanese, collection-langchinese,
  collection-xetex and gnu-freefont (FreeSerif/FreeSans/FreeMono).
- `latexmk_lite.py`: pLaTeX/uLaTeX support (SAGE_LATEX_ENGINE=platex/uplatex);
  after the engine passes it converts the DVI to PDF with dvipdfmx.
- `sage_docbuild/builders.py`: the pdfTeX-only `\pdfmapfile` command in the
  local preamble injection is now guarded by `\ifdefined\pdfmapfile` so that
  pLaTeX/uLaTeX/XeLaTeX builds work too.

### Results
- `ja/tutorial`: **tutorial-jp.pdf (244 KB)** built with upLaTeX + dvipdfmx.
- `zh/tutorial`: **sage_tutorial.pdf (328 KB)** built with XeLaTeX + xeCJK and
  the gnu-freefont TeX Live fonts.
- Earlier plot-enabled PDF check still stands: `en/constructions` with
  SAGE_DOCS_PLOTS=1 contains `\sphinxincludegraphics{{calculus-1}.pdf}`.
- Note: doc builds must be run serially; concurrent Sage processes crashed
  with a lazy_import_cache FileExistsError (shared ~/.sage/cache).  This is
  the same concurrency rule documented in ENVIRONMENT.md.

### Remaining
- Full rebuild of every manual with `SAGE_DOCS_PLOTS=1` is a machine-time
  intensive optional step (list/plan documented).
- T59 (full doctest baseline) continues in the background.
