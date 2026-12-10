## 48. Task-board execution: T12b libhomfly (2026-12-05)

### T12b libhomfly port - DONE (libbraiding deferred to T13)
- libhomfly 1.05 for MSVC was obtained from the conda-forge win-64 package
  (unpacked with conda_fetch.py into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\homfly; no conda
  installation).  Files: Library/include/homfly.h, Library/lib/homfly.lib,
  Library/bin/homfly.dll.
- src/sage/libs/meson.build gained a Windows branch that declares a
  dependency on that prefix (compile_args include dir + homfly.lib), so
  sage/libs/homfly.pyx compiles and links; the extension
  homfly.cp312-win_amd64.pyd (50 KB) was built by run_fullbuild.bat.
- Runtime: homfly.dll depends on gc.dll (Boehm GC); both were copied into
  <env>\Library\bin (already on PATH).
- Verification:
  - sage.features.libhomfly.Libhomfly().is_present() -> True;
  - homfly_polynomial_dict(trefoil) -> {(-4, 0): -1, (-2, 0): -2, (-2, 2): 1}
    (matches the upstream doctest).
- Known limitation: libhomfly's homfly_str() crashes in this Windows build
  (stack buffer overrun 0xC0000409; reproduced with ctypes directly, so it is
  inside the DLL, not the Cython wrapper).  homfly_polynomial_string() is
  therefore guarded on win32 and raises NotImplementedError; the dict-based
  function (used by Sage's Link.homfly_polynomial) works.
- High-level integration: Link.homfly_polynomial itself is still blocked by
  GAP: its cached method hashes the link, which calls Link.braid() ->
  sage.groups.braid -> FreeGroup -> sage.groups.libgap_wrapper (missing).
  This is the GAP gap (T02/T03), not a libhomfly problem.
- libbraiding: no conda-forge win-64 package and its source is not available
  locally (network to its upstream is blocked), so libbraiding.pyx is deferred
  to T13.

### T20 PDF driver resumed
- The opportunistic PDF driver (t20_pdf_all.py, CHUNK=1) was restarted after
  the homfly rebuild; it continues in the background from the remaining mains
  and reference manuals (2/111 done so far).
