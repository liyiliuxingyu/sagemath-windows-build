## 52. Task-board execution: T21 plot docs, T26 build toolkit (2026-12-05)

### T21 documentation plots - DONE (with failure list)
- build_docs_batch.py now honours SAGE_DOCS_PLOTS=1: when set, the
  --no-plot flag is not passed (plots enabled); default remains off to keep
  the PDF/HTML batches fast.
- Sphinx reuses cached doctrees, so to regenerate plots one must delete both
  doc/html/<lang>/<doc> and doc/doctrees/<lang>/<doc> before rebuilding.
- Verified on en/thematic_tutorials (the manual with PLOT directives):
  six PLOT directives ran and the build produced 61 images in
  html/en/thematic_tutorials/_images (a1box.png, a2box.png, BinfA2.png,
  birch.png, ...), build exit 0.
- Failure list (all in vector_calculus, not a plot-pipeline problem):
  vector_calc_cartesian-1/-2, vector_calc_change-1/-2/-3,
  vector_calc_plane-1.  They fail with
  "SystemError: <cyfunction SymbolicRing.symbol ...> returned a result with
  an exception set" - an exception leaking from Sage's symbolic example code,
  the plot directive infrastructure itself works.

### T26 standardized build / verification toolkit - DONE
- New port.py with subcommands: doctor, verify (--quick/--full), build,
  clean, docs, pdf.  doctor checks python/src/build dir/cl/ninja/meson and
  the ecm/dot/pdflatex executables; verify --quick imports Sage and checks
  the libhomfly/coxeter3 features.
- New PORT_BUILD.md: environment, common commands, rebuild recipes (pure
  Python edit / new module / Cython / new C library), verification and
  pitfalls, pointing to STATUS.md/HANDOFF.md as canonical docs.
- New env_sage_dev.bat sets CONDA_PREFIX/PATH/PYTHON* and sources the
  activate.d hooks directly.  Reason: "condabin\activate.bat" (a mamba hook)
  fails with "The system cannot find the path specified"/ACTIVATE_EXIT=1 in
  some non-interactive cmd invocations, leaving python off PATH; setting the
  environment directly is deterministic.  New scripts must call
  env_sage_dev.bat first.
- Verification evidence: python port.py doctor -> all [OK], exit 0;
  python port.py verify --quick -> "Sage 10.10", libhomfly True, coxeter3
  True, exit 0.

### Source discovery: Sage upstream mirror has all optional tarballs
- https://mirrors.mit.edu/sage/spkg/upstream/ contains per-package
  directories with the exact tarballs Sage wants, including:
    coxeter/coxeter-8ac9c71723c8ca57a836d6381aed125261e44e9e.tar.bz2
    libbraiding/libbraiding-1.3.2-actually-1.3.2.tar.gz
    sirocco/libsirocco-2.1.1.tar.gz
    mcqd/mcqd-1.0.tar.bz2
    lcalc/lcalc-2.1.0.tar.xz
  so the previously "unreachable" GitHub sources are in fact available.
  libbraiding/sirocco/mcqd were downloaded into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\
  (libbraiding, sirocco, mcqd) and recorded in T12b/T12d/T13; the correct
  coxeter tarball download needs a retry (first attempt produced a 0-byte
  file).
- rankwidth has no upstream directory (not available yet).

### Task board status
- Completed: T06, T07, T10, T11, T12a, T12b, T12c, T16, T17, T20, T21, T22,
  T23, T24, T26, T27, T29, T30, T31 (19 of 34).
- Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T08, T12d, T13-T15,
  T18, T25, T28, T32.
