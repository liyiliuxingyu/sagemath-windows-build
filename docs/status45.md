## 45. Task-board execution: T20 started, T27 done (2026-12-05)

### T20 full PDF documentation build - STARTED (long running)
- Driver: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t20_pdf_all.py + run_t20.bat.
  It reads docs_build/list_main.txt and list_ref.txt (111 manuals, excluding
  reference_top), skips manuals whose PDF already exists at
  <doc>/pdf/<doc path>/<basename>.pdf, and builds the rest in chunks of 6
  manuals per process via build_docs_batch.py pdf ...; the loop is resumable
  and logs to docs_build/pdf_all.log.
- Environment: SAGE_LATEX_ENGINE=pdflatex (MiKTeX portable + latexmk_lite.py),
  SAGE_NUM_THREADS=1, SAGE_DOC/SAGE_DOC_SRC set, SAGE_DOCBUILD_SKIP_SOURCES=1.
- Status at the end of this round: first chunk (ca/intro, de/a_tour_of_sage,
  de/thematische_anleitungen, de/tutorial, el/a_tour_of_sage,
  en/a_tour_of_sage) is running; 1 manual (en/faq) already built.
- Important observation: with the DSH harness and desktop apps running, this
  4 GB machine has only ~250 MB free; the Sage import of each PDF chunk
  thrashes the page file, so progress is much slower than the standalone
  en/faq test (which took ~9.5 min).  If this turns out to be impractical,
  the fallback is to document that the full PDF set needs a machine with
  more RAM and keep the resumable driver plus a representative subset.

### T27 sagemath_doc_html feature - DONE
- activate.d\zz_offline_tools.bat now exports
  SAGE_DOC and SAGE_DOC_SRC = D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc.
- This is exactly the search path used by the sagemath_doc_html StaticFile
  feature (checks SAGE_DOC/html).
- Verified: sagemath_doc_html().is_present() =
  FeatureTestResult('sagemath_doc_html', True).
- Consequence: doctests gated with "# needs sagemath_doc_html" can now run,
  and the feature inventory no longer reports it missing.

### Task board status
- Completed: T06, T07, T10, T22, T23, T24, T27, T30, T31 (9 of 34).
- In progress: T20 (full PDF, background).
- Next: T11 (matrix_cyclo_dense FLINT-only build; other variants blocked by
  linbox/fflas/givaro), T16/T17 (doctest dispatcher), T29 (Jupyter).
