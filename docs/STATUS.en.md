# SageMath 10.10 native-Windows port - STATUS digest (English)

Chinese original (authoritative, 105+ sections): [STATUS.md](STATUS.md).
This English digest summarises the full history and points to the sections
that matter for continuation.

## 1. Project summary
Native Windows (MSVC) build of SageMath 10.10, no WSL/Cygwin/MSYS2/MinGW,
meson-python editable install in `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312`, running on
a 4 GB Windows machine.  Current state: usable port; capability matrix
139 features / 105 present / 34 absent / 0 errors; task board (T01-T57)
59/59 complete; new residual board T58-T70 running (P0/P1/P2 + bilingual docs).

## 2. Historical milestones (sections 1-89)
- Core build/bootstrap, meson MSVC fixes, editable install, full sage.all
  namespace, Singular/FLINT/NTL/PARI/MPFR integration.
- factory rebuilt from source with NTL and consistently linked; LLP64
  struct-layout fixes for ideals/maps/matrices (positive-dimensional radical).
- P0/P1/P2 native libraries and tools; TOPCOM/gfan/latte/msolve/tdlib/PPL;
  4ti2/nauty/igraph/pycosat; databases; graphviz/ffmpeg/tachyon/threejs/SAT.
- GAP 4.16.1 native port (libgap.dll, gap.exe, Exec subprocess, PATH parsing,
  doctest fd capture); GAP doctests pass.
- Documentation: full HTML (115 index pages, ~434 MB), offline MathJax,
  MiKTeX PDF toolchain; PDFs for English/German/French manuals; plot-enabled
  PDF verified.
- Windows doctest support: in-process serial forker with fd-level capture;
  resumable baseline runner; check_final verification harness.

## 3. Latest sections (90-105) - see STATUS.md for detail
- 90-93: GAP doctest fixes; pexpect GAP; T03/T28 complete.
- 94-98: T33-T48 board: PARI/GP, sage.features enumeration, GAP Exec,
  Cygwin-free modules, gap.exe lifecycle, Cython modules, doctest regression,
  capability matrix, PDFs (25+ manuals), CLI, optional libraries.
- 99: residual board T49+ findings (check_final hang, factory root cause).
- 100: T50 complete - factorization retries; gap.py doctest all pass;
  critical environment fix (GAP runtime link.exe shadow).
- 101: import-speed fix - editable loader caches install plan (250 s -> 7 s);
  T49 complete (check_final 30/31 in 118.6 s).
- 102: T52 French PDFs, MiKTeX hyph-utf8, french.ldf fallback, plot PDF.
- 103: T52/T53/T54/T55/T57 complete; lrslib ported; GAP dynamic modules
  unsupported; linbox/givaro/fflas no win-64 builds; environment docs.
- 104: capability matrix clean (139/105/34/0); doctest driver hardened
  (Popen + taskkill /T); batch 2.
- 105: T51 complete - doctest baseline (batch1 misc 85 ok/17 fail; batch2
  structure complete; cumulative 142 runs/120 ok/22 fail, all failures
  classified); residual board 59/59 done.
- 106 (new): residual board T58-T70 (P0/P1/P2 + bilingual documentation)
  started; all explanation/usage documents now have English originals and
  Chinese translations (BILINGUAL_INDEX.md).

## 4. Key limitations (see LIMITATIONS.md / LIMITATIONS.zh-CN.md)
- factory multivariate QQ factorization nondeterministic (retry mitigation).
- GAP dynamic modules unsupported; compiled GAP packages unavailable.
- linbox/givaro/fflas missing -> 7 Cython modules unavailable.
- Japanese/Chinese PDFs need pLaTeX/CJK engines (not in MiKTeX 24.4).
- external programs (magma/maple/mathematica/...) not ported by design.
- 22 known doctest failures being worked on in T58; full baseline in T59.

## 5. Where to read more
- [HANDOFF.en.md](HANDOFF.en.md) / [HANDOFF.md](HANDOFF.md)
- [ENVIRONMENT.md](ENVIRONMENT.md) / [ENVIRONMENT.zh-CN.md](ENVIRONMENT.zh-CN.md)
- [USAGE.md](USAGE.md) / [USAGE.zh-CN.md](USAGE.zh-CN.md)
- [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md)
- [T18_REGRESSION_auto.md](T18_REGRESSION_auto.md)
