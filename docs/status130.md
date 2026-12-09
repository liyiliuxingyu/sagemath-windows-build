## 130. T91 blocked: GAP_Initialize crashes only when called from a Cython extension frame

### State after rounds 3-5 of T91
- The eager GAP `initialize()` added by the port to `libgap.pyx` was the cause of
  the general Sage import crash; it has been removed (lazy init on first use).
  `from sage.all import *` works and full CI is PASS.
- The remaining GAP problem is narrowly reproducible: **GAP_Initialize crashes
  with 0xC0000005 only when the call is made from inside a Cython extension
  module frame** (sage.libs.gap.util / a debug helper in it).

### Evidence collected in round 5
- The identical call from **plain C works**:
  - a ctypes-loaded MSVC C DLL calling GAP_Initialize with the same argv and
    trivial callbacks succeeds (GAP init + eval), even after importing full
    sage.all;
  - a plain-C Python extension module (`t91_modh.pyd`, built with the same
    GAP headers, forced prelude and libgap.lib) also succeeds.
- Calling via ctypes **from Python module scope** works even after importing
  `sage.libs.gap.util` (GAP init ok); the same code inside a Cython helper
  function crashes.
- Ruled out: callbacks (NULL, nogil no-op, C callbacks), argv lifetime,
  dlopen re-globalization hack, libgap.dll rebuild, import library mismatch,
  libgmp-10.dll copies, DLL-directory registration, cysignals presence,
  GAP memory size, sage.gaprc, package scanning.

### Blocking condition (3rd consecutive round)
GAP_Initialize crashes when invoked from the Cython extension module
(`sage.libs.gap.util.initialize`), while the same call from C/ctypes works.
Resolving it needs one of:
1. a clean reboot of the machine followed by a retest (the crash appeared
   mid-session and may be OS/runtime state);
2. a larger refactor moving GAP initialization into a plain-C helper loaded
   from Python (the plain-C path is proven to work), with GAP callbacks
   passed as raw function pointers from Python;
3. rebuilding the GAP kernel/headers with the same toolchain as the rest of
   the port.

### Impact
- T89 GAP package testing, GAP doctests and the GAP part of the portable
  launcher verification remain blocked until this is solved.
- Everything else is verified: full CI PASS, bundle verification PASS,
  doctest baseline ok 235/expected 17, capability 114/139.
