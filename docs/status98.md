## 98. Round 4: T44/T48 complete, T46 verification, T47 partial (2026-12-07)

### T44 - documentation PDFs (complete)
- Fixed polyglossia under the older MiKTeX kernel: define
  `\g__xpg_unibidi_str` with a default before use, and clean stale
  `.aux/.toc` files (an old `.toc` referenced Babel's `\babel@toc`).
- Full batch for all book-level manuals: **25 PDF manuals built** (en, de, el,
  es, hu, it, pt, ru, tr, ca/intro, en/reference, en/website, ...), PDF count
  14 -> 26.
- Failures analysed: `en/reference/<section>` pseudo-doc names are not valid
  PDF documents (instant SystemExit, expected); French/Japanese/Chinese books
  fail because the MiKTeX install has no hyphenation patterns for those
  languages (language.dat.lua contains only english) - documented.
- Offline MathJax verified: `_static/mathjax/tex-chtml.js` present,
  **1401 local references, 0 CDN references**.
- `sage --docbuild --help` works (sage_docbuild driver).

### T48 - libSingular multivariate factorisation (conclusion: limitation)
- `A*B^2` (A = x^6-2x^3y^2-x^2y^3+y^4, B = x^5-y^2) is reducible but
  `factor()` returns it unchanged; char p and small/odd variants factor fine.
- standalone Singular.exe `factorize` on the same polynomial did not finish
  in 15+ minutes (killed); library path silently returns the input.
- factory build contains all factorisation objects; the failure is in the
  native factory algorithm/runtime configuration - out of scope for this
  round, recorded as a known Windows-port limitation.

### T46 - final verification
- `python port.py verify --quick` -> RC=0 (Sage 10.10, libhomfly/coxeter3 ok)
- `python port.py verify --full` -> RC=0 (wrapper run_final_verify.bat)
- `sage --version` -> 10.10; smoke: ZZ(2)+2=4, SymmetricGroup(4).order()=24,
  libgap Size(SymmetricGroup(5))=120
- GAP doctests (util/element/libgap) -> All tests passed
- `sage -t src/sage/interfaces/gp.py` -> All tests passed (after fixing the
  GP temp-file backslash escaping and providing PARI galdata at
  D:/sn/winports/pari-data/share/pari with GP_DATA_DIR)

### T47 - optional libraries (partial)
- installed via pip (allowed): `lrcalc` (feature `lrcalc_python` now
  present), plus `ptyprocess`/`rubiks`/`cvxopt` attempts.
- Remaining absent features are external programs (magma, maple, mathematica,
  matlab, octave, giac, fricas, gurobi, ...), heavy C libraries needing a
  native port (brial, csdp, flatter, plantri, buckygen, benzene, rankwidth,
  linbox/givaro), or data packages; documented in CAPABILITY_MATRIX.
