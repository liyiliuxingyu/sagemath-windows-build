## 63. Task-board execution: T01 GAP feasibility - DONE (2026-12-06)

### GAP on native Windows: feasible (official binary distribution)
- The official GAP Windows installer gap-4.16.1-x86_64.exe (820,472,871
  bytes) was downloaded through the https://gh-proxy.com/ prefix (direct
  GitHub is unreachable); the file matches the Content-Length announced by
  the proxy.
- It is an Inno Setup 6.7.1 installer; 7-Zip cannot open it and innoextract
  1.9 rejects it ("Unexpected setup loader revision: 2"). It was installed by
  running the installer silently (/VERYSILENT /SUPPRESSMSGBOXES /NORESTART
  /CURRENTUSER); because the distribution bundles its own MSYS2 runtime it
  went to C:\Program Files\GAP-4.16.1 regardless of /DIR, and a copy is now
  in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap.
- Layout: an MSYS2 runtime tree plus a native GAP build in
  runtime\opt\gap-4.16.1 with gap.exe, libgap.dll, src/ headers
  (libgap-api.h, libgap-intern.h, gap.h, objects.h, boehm_gc.h, ...), pkg/,
  share/.
- Prototype verified: with runtime\bin and runtime\opt\gap-4.16.1\bin on
  PATH, ctypes.WinDLL(libgap.dll) loads and
  gap.exe -q -c "Print(1+1);QUIT;" exits 0.
- T01 deliverables: T01_GAP_PLAN.md (feasibility, installation recipe,
  binary-link plan for T02: dumpbin exports -> libgap.lib, gap/ header
  layout, meson Windows dependency, risk notes: GAP 4.16.1 vs Sage's expected
  4.15.1, GCC-built DLL called from MSVC, MSYS2 runtime DLLs required on
  PATH).

### T05 maxima_lib - still blocked
- Maxima 5.49.0 sources, autoconf variables and the compile-file patch are
  ready, but the conda ECL fails while compiling the first Maxima file with
  "GetNumberOfConsoleInputEvents() failed"; < nul and a *debugger-hook* do not
  help.  This may be an ECL console/initialisation problem in non-interactive
  contexts.  Recorded as the next blocker for T05.

### Task board
- Completed: 28 of 34.  Remaining: T02/T03 (GAP bindings/permgroups), T05,
  T09, T28, T32 (blocked by the remaining tasks).
- T20 PDF driver: to be restarted after these investigations.

### Next steps
- T02: create libgap.lib from libgap.dll, set up the gap/ include layout,
  patch meson and build sage.libs.gap + libgap_wrapper + matrix_gap.
- T03: once T02 works, restore the permutation-group subsystem and run the
  GAP-gated doctests.
- T05: investigate the ECL console failure (maybe run ECL with a console
  attached, or build Maxima fasls with a different Lisp if available).
