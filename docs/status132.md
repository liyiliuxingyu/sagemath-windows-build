## 132. Option 3 executed: full native GAP kernel/header rebuild; crash persists

### What was rebuilt
- Rebuilt all GAP 4.16.1 kernel sources with clang-cl/MSVC from
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src` (75 C units + opers.cc + libgap-api.c),
  linked a fresh `libgap.dll` (new hash 45D3D67E...) and import library
  `libgap.lib` from the regenerated export list.
- Fixed the staged public headers: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\include\gap\config.h`
  was still the **Cygwin** configuration (`SIZEOF_LONG 8`, HAVE_FORK/
  HAVE_DLOPEN/HAVE_PTHREAD, no SYS_IS_MSVC) while the native kernel was built
  with the MSVC configuration (`SIZEOF_LONG 4`, `SYS_IS_MSVC`).  The MSVC
  `config.h` from `gap-msvc/build` is now installed into the staged include
  tree (Cygwin file kept as config.h.cygwin.bak).
- Recompiled `sage.libs.gap` extension modules from scratch against the
  consistent headers and the new import library; copied the new DLL to
  `build/cp312/src/sage/libs/gap/` and the GAP runtime directory.

### Verification
- New kernel smoke test (ctypes, bare Python): GAP_Initialize + GAP_EvalString
  succeed.
- A minimal Cython extension (manual declarations, no GAP headers, static
  argv, noop callbacks) initializes GAP successfully, as do variants with GAP
  headers, dynamic argv and a Cython `with gil` callback - i.e. the rebuilt
  kernel and headers are usable.
- Sage core after the rebuild: `from sage.all import *` works repeatedly,
  `import sage.libs.gap.libgap` works, full CI PASS
  (doctor/verify_quick/check_final 90.7 s).
- **However**, the real `sage.libs.gap.util.initialize()` path still crashes in
  GAP_Initialize (0xC0000005), exactly as before the rebuild.

### Conclusion
The option-3 rebuild produced a consistent native GAP kernel/header set and is
retained (it also fixes the Cygwin/MSVC config mismatch), but it does not
resolve T91: the crash depends on the caller context (Cython frame inside the
full Sage import graph / package import) rather than on kernel or header
consistency.  Next practical step is a clean machine reboot retest; if that
does not help, the remaining route is a top-level (sitecustomize/launcher)
GAP initializer or accepting GAP as an unsupported optional interface.
