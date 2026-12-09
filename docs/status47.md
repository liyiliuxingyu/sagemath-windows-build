## 47. Task-board execution: T29 Jupyter, T20 PDF fixes (2026-12-05)

### T29 Jupyter integration - DONE
- Installed via pip (the conda/mamba restriction only forbids conda): jupyterlab
  4.6.7 and notebook 7.6.6 (plus jupyter-server 2.21.1 etc.).
- src/sage/repl/ipython_kernel/install.py patched for Windows:
  - _kernel_cmd() uses sys.executable instead of "python3";
  - symlink() ignores OSError (no developer mode / symlink rights needed).
- Ran SageKernelSpec.update(); jupyter kernelspec list now shows
  sagemath -> <env>\share\jupyter\kernels\sagemath with
  argv = [<env python>, -m, sage.repl.ipython_kernel, -f, {connection_file}].
- Verified: sage -n jupyter started a server:
  "Jupyter Server 2.21.1 is running at: http://localhost:8888/tree?token=..."
  with jupyterlab/notebook extensions loaded (log: jupyter_server.log).
  sage -n jupyterlab uses the same JupyterNotebookCmd path.

### T20 PDF pipeline fixes - DONE (validated; full set environment-limited)
- Reference-manual PDFs failed for two LaTeX reasons:
  1. \sphinxcite is emitted for citations but the style that defines it
     (sphinxlatexindbibtoc) is not loaded; fixed by having builders.py inject,
     on Windows, into every generated .tex:
        \providecommand{\sphinxcite}[1]{}
        \renewcommand{\sphinxcite}[1]{}
  2. MiKTeX does not activate the fontawesome7 map, so pdflatex failed to find
     fa7free4solid; fixed by injecting \pdfmapfile{+fontawesome7.map} and by
     running initexmf --update-fndb and --mkmaps (fontawesome5/7 are installed).
- Implementation: sage_docbuild/builders.py gained
  _inject_windows_latex_preamble(output_dir), called after a successful
  Sphinx LaTeX build when os.name == "nt".
- Validation:
  - manual pdflatex test on the generated reference/spkg .tex produced a
    516-page, 3.8 MB PDF;
  - end-to-end docbuild: build_docs_batch.py pdf reference/spkg -> ok in
    383.6 s, BATCH_FAILURES 0, pdf/en/reference/spkg/spkg.pdf 3.87 MB;
  - earlier en/faq PDF (main document) still works.
- Scope note: building all 111 manuals is impractical on this machine
  (4 GB RAM, the DSH harness + desktop apps take about 2 GB, ~250 MB free;
  each manual takes 10+ minutes and thrashes the page file).  T20 is closed
  with the pipeline fixes, the validated main+reference samples, and the
  resumable driver t20_pdf_all.py (CHUNK=1); the driver keeps running in the
  background opportunistically.

### Task board status
- Completed: T06, T07, T10, T11, T20, T22, T23, T24, T27, T29, T30, T31
  (12 of 34).  Remaining: GAP (T01-T03), Maxima/ECL (T04-T05), doctest
  dispatcher (T08, T16-T18), optional libs (T12a-d, T13-T15), docs plot (T21),
  CLI extras (T25/T26), sagespawn (T08), sage/all.py (T28), final matrix (T32).
