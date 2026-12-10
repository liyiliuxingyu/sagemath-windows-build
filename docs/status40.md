## 40. Offline toolchain and doctest batch (2026-12-05, second round)

### 40.1 graphviz dot
- Portable Graphviz was assembled without conda/mamba: the conda-forge
  `graphviz` package and its runtime dependency closure were downloaded as
  `.conda` files and unpacked into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz (a standalone
  prefix; see D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\conda_fetch.py).
- D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz\Library\bin is added to PATH by the env
  activation hook env\etc\conda\activate.d\zz_offline_tools.bat.
- Verified: `dot -V`; rendering of SVG/PNG/PDF test graphs works;
  `sage.features.graphviz.dot().is_present()` returns True.

### 40.2 Local MathJax (offline HTML docs)
- MathJax 3 assets were taken from the PyPI wheel
  `sphinx-mathjax-offline-0.0.2` (106 files, including 23 font files) and
  installed into <env>\share\mathjax, which is the default MATHJAX_DIR.
- `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\offline_mathjax.py` copies that tree to
  <docs>/html/_static/mathjax and rewrites every HTML page to use a
  depth-relative local path.  Result: 1402 pages rewritten; 0 pages still
  reference the jsdelivr MathJax CDN; 3947 pages scanned.
- The Jupyter widgets CDN script is still referenced by some pages (separate
  issue, unrelated to MathJax).

### 40.3 Minimal LaTeX (MiKTeX portable) and PDF docs
- A complete minimal LaTeX toolchain is available from the conda-forge
  `miktex` package (MiKTeX 24.4 Portable), unpacked into
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt; the engine directory
  ...\Library\miktex\texmfs\install\miktex\bin\x64 is on PATH via
  zz_offline_tools.bat.  It provides pdflatex/lualatex/xelatex, dvipng,
  bibtex, makeindex, kpsewhich etc.
- Packages are fetched on demand from the TUNA MiKTeX repository
  (https://mirrors.tuna.tsinghua.edu.cn/CTAN/systems/win32/miktex/tm/packages/),
  configured with initexmf.
- latexmk and xindy are Perl scripts and are not available; the port uses
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\bin\latexmk_lite.py (a Python driver that runs
  the needed engine passes plus makeindex) and sage_docbuild/builders.py was
  patched so that DocBuilder.pdf() uses it on Windows.
- Latex engine: sage_docbuild/conf.py now honours SAGE_LATEX_ENGINE
  (default lualatex).  lualatex in this MiKTeX package set hits a
  polyglossia/babel version mismatch, so the port builds PDFs with
  SAGE_LATEX_ENGINE=pdflatex.
- Verified PDF build: `build_docs_batch.py pdf en/faq` finished in 566 s and
  produced build/cp312/src/doc/pdf/en/faq/faq.pdf (351 KB).  The full docs
  were built as HTML only before; PDF for all manuals can now be built with
  the same driver (not yet run for all manuals).

### 40.4 Sage doctest on Windows: serial forker
- The POSIX dispatcher relies on os.fork; the parallel forker cannot work on
  Windows.  The port now uses Sage's in-process serial dispatcher:
  - sage/doctest/forker.py: DocTestDispatcher.dispatch() returns
    serial_dispatch() on win32;
  - sage/doctest/__main__.py: HOME fallback for DOT_SAGE;
  - sage/doctest/external.py: stray `sys` import fixed (was missing);
  - sage/cli/__init__.py: `sage -t` / `sage --test` now dispatches to
    `sage.doctest` (adding --serial unless --parallel was requested), which
    re-enables the familiar `sage -t` command on Windows.
- Verified: `sage -t D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_demo.py` -> 3 tests,
  all passed, exit 0; `sage -t src/sage/geometry/polyhedron/ppl_lattice_polytope.py`
  ran 176 tests (18 failures, see below).
- Known limitations of the serial forker: no per-file timeout, no
  interruption support, and module state persists between files (that is
  standard `--serial` behaviour).  Parallel doctests remain unavailable
  (they need fork).
- The 18 failures of ppl_lattice_polytope are all
  `ModuleNotFoundError: No module named 'sage.libs.gap.element'` triggered
  by sage.groups.perm_gps.permgroup importing libgap; this is the known
  absence of GAP in this port, not a doctest-runner problem.

### 40.5 glucose-syrup (pthread support)
- POSIX threads for MSVC were taken from the conda-forge `pthreads-win32`
  package (pthread.h + pthread.lib + pthreadVSE2.dll), unpacked into
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pthreads.
- Source patches in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\glucose_ex\glucose-syrup-4.1:
  parallel/Main.cc guards the POSIX rlimit/setrlimit block with #ifndef
  _WIN32; parallel/MultiSolvers.cc gains a Windows cpuTime() using clock().
- Built with MSVC (D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\glucose\syrup\build_syrup.bat)
  into glucose-syrup.exe (130 KB), installed into <env>\Library\bin
  together with pthreadVSE2.dll.
- Verified: SAT instance -> `s SATISFIABLE` (exit code 10, model correct),
  UNSAT -> `s UNSATISFIABLE` (exit code 20); Sage's GlucoseSyrup solver
  returns (None, True, True) for a SAT instance and False for an UNSAT one.
- Minor known issue: DIMACS solver temp files are sometimes still held by a
  child process at interpreter exit, producing an atexit PermissionError
  ("file in use") after the solver result was already returned; the solver
  itself works.

### 40.6 4d reflexive polytopes database
- The original URL ftp.sparcs.org is unreliable; working mirrors of the
  spkg/huge tree were found: mirrors.aliyun.com/sagemath, mirror.nju.edu.cn,
  www.mirrorservice.org (and mirrors.mit.edu).  aliyun was fastest
  (~6-7 MB/s).
- polytopes_db_4d-1.0.spkg (9.24 GB, tar.bz2) was downloaded from
  https://mirrors.aliyun.com/sagemath/spkg/huge/polytopes_db_4d-1.0.spkg and
  extracted (18 000 members, 10.8 GB) into
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\polytopes_4d_extract.
- Its spkg-install copies src/* into $SAGE_SHARE/reflexive_polytopes; the
  Hodge4d directory (all.d000h0?? files) was copied to
  <env>\share\reflexive_polytopes\Hodge4d, next to the existing Full2d/
  Full3d data.  Feature check/validation follows in section 41.

