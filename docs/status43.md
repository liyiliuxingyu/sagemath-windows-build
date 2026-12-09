## 43. Task-board execution: T22, T30, T31 (2026-12-05)

### T22 offline MathJax integrated into the docs pipeline - DONE
- build_docs_batch.py now calls localize_mathjax(html_root, since) after every
  successful HTML manual build:
  - copies <env>\\share\\mathjax to html/_static/mathjax once,
  - walks the html tree and rewrites MathJax script URLs only for files whose
    mtime is >= the build start (incremental; no full-tree rescan cost),
  - replaces both the CDN URL and the absolute MATHJAX_DIR path with a
    path relative to the page directory,
  - can be disabled with SAGE_DOCS_OFFLINE_MATHJAX=0.
- Unit test: crafted page in a temp html root containing the CDN URL was
  rewritten to ../_static/mathjax/tex-chtml.js, assets copied (UNIT OK).
- End-to-end: touched src faq-usage.rst to force a rebuild; log shows
  "localized MathJax in 1 pages", en/faq ends with 0 CDN references.
  Evidence: test_t22_unit.py, docs_build/test_t22c.log.

### T30 build/memory strategy documented - DONE
- BATCH_STRATEGY.md records the 4 GB constraints and the proven batch sizes:
  inventory 40 docs/process, HTML 8 docs/process, PDF one manual per process,
  serial doctests, -j1 builds, meson reconfigure cost (~5-8 min), data and
  tool locations, script list, and the rule "at most 2 heavy processes at once".

### T31 4d polytopes data externalized - DONE
- The 11 GB reflexive polytopes data was moved from
  <env>\\share\\reflexive_polytopes to
  D:\\sn\\winports\\sage-data\\reflexive_polytopes (same-volume move, fast).
- env\\etc\\conda\\activate.d\\zz_offline_tools.bat now exports
  POLYTOPE_DATA_DIR=D:\\sn\\winports\\sage-data\\reflexive_polytopes, which is
  exactly the override sage.features.databases uses.
- Verified after the move: polytopes_db True, polytopes_db_4d True,
  PALPreader(2) returns 16 polygons, Reflexive4dHodge(1,101) works.
  Evidence: test_t31.log. The env share is now ~11 GB smaller.

### Task board status at this point
- Completed: T06, T07, T10, T22, T30, T31 (6 of 34).
- Pending next: T23/T24 (sage CLI: docbuild/install/sh/pip wrappers),
  T11 (matrix/linbox deps decision), T20 (full PDF docs, long),
  T16/T17 (doctest dispatcher), then the rest per priority.
- T11/T13 task descriptions were annotated with the finding that
  matrix_cyclo_dense / modn_dense_float / modn_dense_double /
  matrix_rational_sparse depend on fflas-ffpack/givaro/linbox, which are not
  built in this port (matrix_modn_dense_flint is the available alternative).
