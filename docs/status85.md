## 85. Native libgap works end-to-end (2026-12-06)

### Milestone
The native MSVC-built libgap now initializes and evaluates GAP code, with no
Cygwin dependency at all:

    loading D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\libgap.dll
    initializing (with patched sage.gaprc)
    GAP_INIT_OK
    EVAL b'1+2;'             -> bag pointer
    EVAL b'Factorial(10);'   -> bag pointer
    EVAL b'Length([1,2,3]);' -> bag pointer
    NATIVE_LIBGAP_SMOKE_OK

gap.exe (native GAP executable, statically linked from the same objects) also
bootstraps the whole GAP library successfully.

### Additional porting fixes in this round
- SIZEOF_LONG: the config.h derived from the Cygwin build claimed SIZEOF_LONG 8;
  on Windows LLP64 sizeof(long) is 4. integer.c's CLog2UInt therefore used
  __builtin_clzl (32-bit) and produced wrong log2 values for large integers,
  which made GaloisField recurse infinitely (recursion depth trap / stack
  overflow during library loading). config.h now says SIZEOF_LONG 4; after
  this the GAP library initialises completely.
- readline stubs (earlier in this round): no-op BINDKEYSTOGAPHANDLER /
  READLINEINITLINE / BINDKEYSTOMACRO registered when HAVE_LIBREADLINE is
  absent; the GAP library references them unconditionally.
- sage.gaprc (Sage source tree): autoloaded GAP packages disabled on Windows.
  The official GAP installation contains these packages but their kernel
  modules are Cygwin DLLs and native GAP has no dynamic loading (LoadPackage
  would abort libgap initialisation). Kept ColorPrompt and InfoLevel handling.
- Larger 64 MB stack for native gap.exe (link with /STACK:67108864).
- libgap.dll is linked with /MAP: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\libgap.map.

### Debug instrumentation still in the tree (to clean up before final delivery)
- src/plist.c, src/opers.cc, src/error.c, src/funcs.c, src/gap.c,
  src/main.c, src/libgap-api.c: [DBG-*] fprintf debug output.
- GAP library lib/type.g has #DBG/#NR debug prints (backup type.g.orig).
- src/main.c has a GAP_USE_LIBGAP_API test mode (harmless, but should be
  removed or documented).
- The DLL currently loads with real Python callbacks in the smoke test.

### Next steps for T02
1. Point the Sage meson gap dependency on Windows at the native tree
   (headers: D:/sn/winports/gap-msvc/src, lib: .../libgap.lib) and rebuild
   the sage.libs.gap / groups.libgap_wrapper / matrix_gap extension modules.
2. Make sure python.exe can load libgap.dll (copy libgap.dll + libgmp-10.dll
   + zlib.dll next to the extension modules or onto PATH), and confirm that
   error callbacks work from Python.
3. Run the T02/T03 tests (libgap(1+2), permutation groups) and then T28.
