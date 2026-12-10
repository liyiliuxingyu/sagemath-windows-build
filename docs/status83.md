## 83. Native MSVC libgap build (route A) - major progress (2026-12-06)

### What was built
A **native MSVC-built libgap.dll** now exists, completely independent of the
MSYS2/Cygwin GAP binaries:

- Workdir: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
  - src/ (GAP 4.16.1 kernel sources copied from the installer, with local patches)
  - include/ (POSIX shim headers for MSVC/clang-cl)
  - build/ (patched config.h + version.h/version.c)
  - obj/ (compiled objects), logs_full/, cclogs/
  - libgap.dll (2,079,232 bytes, LINK_RC=0) and libgap.lib (import library)
  - gap_native_exact.def (exports generated from the linked objects)
- Compiler strategy: **clang-cl** (from the conda env) for the C and C++ kernel
  sources, MSVC **cl** for libgap-api.c, MSVC linker for the DLL. clang-cl
  handles the GNU C extensions (designated initializers, VLAs, empty varargs,
  etc.) which plain cl rejected.
- Sources compiled: 73 C files + 7 C++ files (opers.cc, permutat.cc, pperm.cc,
  trans.cc, collectors.cc, objfgelm.cc, objpcgel.cc) + version.c + shims.c.
  Excluded: main.c (executable entry), boehm_gc.c/julia_gc.c (unused GC
  backends), compstat_empty.c (alternative to compstat.c).
- Public API: 1669 exports, including GAP_Initialize, GAP_EvalString,
  GAP_MarkBag, GAP_CollectBags etc.

### Porting changes (documented for future sessions)
- POSIX shims in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include (unistd.h, termios.h,
  dirent.h, dlfcn.h, sys/time.h, sys/resource.h, sys/wait.h, sys/mman.h,
  sys/select.h, sys/ioctl.h, pty.h, spawn.h, poll.h, sys/utsname.h) plus
  shims.c implementing them over Win32 (file I/O, directory enumeration,
  dlopen via LoadLibrary, sbrk via VirtualAlloc reserve/commit, stubs for
  fork/pty/posix_spawn/signal functions).
- compat header gap_msvc_compat.h: GCC attribute/builtin/endian macros,
  MSVC sigaction/sigemptyset stubs, signal constants, exp10, _setjmp/_longjmp
  mapping, S_IS* macros, GAP_DISABLE_SUBPROCESS_CODE.
- Source patches: libgap-api.h MSVC stack-frame branch; gvars.c/gasman.c
  inline -> external definitions; setjmp/longjmp renames; gap.c environ ->
  __p__environ(); sysfiles.c _stat/_mkdir; saveload LoadString rename
  (reverted later); limit/specfn etc from the Maxima work are unrelated.
- config.h derived from the Cygwin config, dropping features not available on
  MSVC (fork/pthread/pty/spawn/readline/sigaction/getrusage/select/dlopen/
  clock_gettime etc.), keeping HAVE_SBRK (implemented over VirtualAlloc).

### Current runtime state
- The DLL loads and GAP_Initialize runs far enough to start reading the GAP
  library: it fails at lib/type.g:344 with
  'Error before error-handling is initialized: [ "List Element: <list>[1]
  must have an assigned value" ]' and then the process dies with 0xC0000028.
- This is a bootstrap-level kernel issue (a builtin used by
  DeclareRepresentation returns a list with an unbound element), to be debugged
  next.  No Cygwin dependency remains, so this is a genuine progress milestone
  toward T02/T03.

### Next steps
1. Debug the lib/type.g:344 failure (compare kernel tables/builtins; likely a
   config-dependent feature such as HAS_... or a missing builtin init).
2. Once GAP_Initialize succeeds, rebuild Sage's libgap .pyd modules against
   the new libgap.lib (meson gap dependency points to the new prefix), then
   restore and test T02/T03.
