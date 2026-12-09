## 41. Second-round verification (2026-12-05)

### 4d reflexive polytopes: usable
- DatabaseReflexivePolytopes('polytopes_db_4d').is_present() -> True.
- sage.geometry.polyhedron.palp_database.Reflexive4dHodge(1, 101) returns
  the 4-d reflexive polytopes with (h11, h12) = (1, 101); the first one is a
  4-dimensional polyhedron in ZZ^4 with 5 vertices.
- To make this work the port also needed a small PALP-interface patch:
  sage/interfaces/process is a POSIX-only Cython module that is not built in
  this port, so palp_database.py now defines a local subprocess-based
  terminate() context manager on win32.  The PALP executables themselves
  (class.x, poly.x, nef.x, cws.x and their 4d/5d/6d variants) were already
  built and are in <env>\Library\bin.

### graphviz: usable
- sage.features.graphviz.dot().is_present() -> True (dot.EXE found on PATH);
  test graphs render to SVG/PNG/PDF.
- Note for doctests: the graphviz feature is gated with the optional tag
  "graphviz" (e.g. posets.tikz / dot2tex tests); those use dot2tex/latex and
  are not needed for dot itself.

### Local MathJax: usable offline
- Sample page html/ca/intro/index.html now has
  <script src="../../_static/mathjax/tex-chtml.js">, the target exists, the
  MathJax tree with its 23 woff fonts is in html/_static/mathjax, and a
  re-scan of all 3947 HTML pages finds 0 remaining MathJax CDN references
  (1402 pages use the local copy).
- The post-processing step is offline_mathjax.py; run it again after any
  docs rebuild (build_docs_batch.py still passes --use-cdns to Sphinx).

### Minimal LaTeX / PDF: usable
- faq.pdf built through the normal docbuild pipeline:
  build/cp312/src/doc/pdf/en/faq/faq.pdf (351 KB), with
  SAGE_LATEX_ENGINE=pdflatex and the MiKTeX-portable toolchain.

### Sage doctest on Windows: works
- sage -t doctest_demo.py: 3 tests, all passed, exit code 0.
- sage -t src/sage/geometry/polyhedron/ppl_lattice_polytope.py: 176 tests,
  18 failures; all failures are the known missing-GAP limitation
  (sage.libs.gap.element is not available, so
  sage.groups.perm_gps.permgroup cannot be imported), not runner errors.
- The Windows runner is the in-process serial dispatcher; there is no
  parallel doctesting and no per-file timeout on this platform.

### glucose-syrup: usable
- <env>\Library\bin\glucose-syrup.exe; SAT/UNSAT return codes and models
  are correct; sage.sat.solvers.dimacs.GlucoseSyrup returns
  (None, True, True) for a satisfiable instance and False for an
  unsatisfiable one.

### Known limitations / follow-ups
- GAP is not part of this port, so permutation-group code paths that import
  sage.libs.gap (and doctests using them) fail with ModuleNotFoundError.
- PDF documentation was only built for en/faq; the remaining manuals can be
  built with build_docs_batch.py pdf <manual> (slow but working).
- latexmk/xindy are unavailable (Perl scripts); latexmk_lite.py does the
  engine passes and makeindex, so the PDF index may be produced by
  makeindex rather than xindy.
- DIMACS SAT solver: a temporary-file PermissionError can be printed by an
  atexit handler because the solver child holds the file briefly; results
  are unaffected.
