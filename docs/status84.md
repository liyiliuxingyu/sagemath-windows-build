## 84. Native GAP: bootstrap bugs found and fixed (2026-12-06)

### Fixed: LLP64 popcount bug (root cause of the type.g failure)
- COUNT_TRUES_BLOCK in blister.c used __builtin_popcountl(block); on Windows
  LLP64 'long' is 32 bit while GAP's UInt is 64 bit, so bits above 31 were
  silently ignored.  NEW_FLAGS/SET_ELM_FLAGS set a bit at position > 32, the
  popcount returned 0, TRUES_FLAGS returned an empty list, and
  lib/type.g:344 (InstallTrueMethodNewFilter for a representation) died with
  'List Element: <list>[1] must have an assigned value'.
- Fix: use __builtin_popcountll((unsigned long long)block) on _WIN32/_MSC_VER.
  After this fix GAP bootstraps past type.g and loads most of the library.

### Fixed: readline stubs
- The GAP library (cmdledit.g) references BINDKEYSTOGAPHANDLER /
  READLINEINITLINE / BINDKEYSTOMACRO unconditionally, but they are only
  registered by sysfiles.c when HAVE_LIBREADLINE is defined (not on our
  MSVC build).  Added no-op stub functions + unconditional GVarFuncs
  registration in sysfiles.c.

### Current state of the native gap.exe
- Native gap.exe now reads the GAP library far into initialization
  (type.g, cmdledit.g, ...) instead of dying at type.g.
- It then terminates with 0xC00000FD (stack overflow); the last debug output
  is from flag processing, no GAP error message.  Next: find/avoid the deep
  recursion (possibly a missing stack-size setting for the executable, or
  recursion in the library initialisation; compare with Cygwin gap.exe).

### Debug instrumentation currently in tree (remember to remove/revert)
- src/plist.c: [DBG-ELM] prints in ElmPlist length check
- src/opers.cc: [DBG-NEWFILTER], [DBG-TRUES-ENTRY], [DBG-TRUES] prints
- src/error.c: [DBG-ERR] prints caller address/module base
- GAP library lib/type.g: #DBG / #NR debug prints (backup: type.g.orig)
- gap.exe is linked with /MAP (gap.map) for address resolution.

### Files
- Native GAP build tree: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
  (libgap.dll 2,079,232 bytes; gap.exe ~2,010,624 bytes; gap.map)
- POSIX shim headers/impl, compat header, config.h, object dirs and logs are
  all inside that tree.
