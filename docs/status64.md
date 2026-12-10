## 64. T02 GAP bindings: modules built, runtime init hangs (2026-12-06)

### Build succeeded
- Generated an import library for the official GAP 4.16.1 Windows
  libgap.dll: dumpbin listed 1598 exports -> libgap.def -> libgap.lib
  (MSVC lib.exe).
- Headers copied into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\include\gap (97 headers) plus
  shims: dlfcn.h (LoadLibrary/GetProcAddress), unistd.h, and a patched
  libgap-api.h with an MSC_VER branch using _AddressOfReturnAddress() for
  GAP_EnterStack().  /FI gap_msvc_compat.h provides __attribute__,
  __builtin_expect, GCC endianness macros, SIGALRM/SIGCHLD, struct sigaction
  and sigemptyset/sigaction stubs.
- meson: the "gap" dependency has a Windows branch (include dirs + libgap.lib),
  analogous to the other ported optional libraries.
- FULLBUILD=0: built element/libgap/util.pyd, groups/libgap_wrapper.pyd,
  groups/matrix_gps/group_element_gap.pyd, matrix/matrix_gap.pyd.

### Build-environment fixes discovered on the way
- The conda activate.d flang hook exports LDFLAGS with
  -Wl,-defaultlib:...clang_rt.builtins... which meson turned into
  c_link_args; MSVC link then failed with "unknown option -- W".  Fixed by
  clearing LDFLAGS in the build scripts (env_sage_dev.bat, run_fullbuild.bat)
  and by "meson configure -Dc_link_args= -Dcpp_link_args=".
- The conda environment puts GNU link.exe (mingw-w64/usr bin) on PATH, which
  shadows MSVC link.exe when activation happens after vcvars64.  Fixed by
  calling vcvars64 again after activation in run_fullbuild.bat.
- GAP util.kernel_info() runs "gap --systemfile ..."; with %GAP_PREFIX% on
  PATH it prints 4.16.1 / x86_64-pc-cygwin-default64-kv11 / roots.

### Runtime issue
- "from sage.libs.gap.libgap import libgap; libgap(1+2)" does not finish:
  the process spins at high CPU without output during GAP initialization.
  GAP's official Windows build is an MSYS2/Cygwin-runtime build; loading
  libgap.dll into the native Python process initializes the Cygwin runtime in
  a non-Cygwin process, which appears not to work.
- Next options: (1) use gap.exe through a subprocess interface (sage's
  sage.interfaces.gap pexpect path with WindowsSpawn); (2) look for a native
  MSVC libgap build; (3) build libgap with MSVC from the GAP source tree.

### Task board
- 28 of 34 completed.  T02 in progress (build done, runtime blocked).
  Remaining: T02, T03, T05, T09, T28, T32.
