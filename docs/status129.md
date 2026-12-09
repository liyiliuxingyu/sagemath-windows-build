## 129. T91 progress: eager GAP init was the core-Sage blocker; lazy init restores sage.all

### Root cause of the core-Sage crash
- The port had added an eager `initialize()` call at the end of
  `sage/libs/gap/libgap.pyx` (to keep GAP startup diagnostics out of the
  first doctest).  On this machine that call crashes with 0xC0000005 inside
  `GAP_Initialize` (nondeterministically, then reliably).
- Because `sage.all` imports the GAP interfaces, this made **any** Sage
  import crash.

### Fix applied
- Removed the eager `initialize()` from `libgap.pyx`; GAP is now initialized
  lazily on first use (as upstream Sage does).
- With this change:
  - `from sage.all import *` works reliably (verified twice, including
    factor(123456));
  - `import sage.libs.gap.libgap` works;
  - full CI PASS (doctor, verify_quick, check_final).

### Remaining T91 problem
- The first *actual GAP use* (e.g. `libgap.eval('1+1')`) still crashes in
  `GAP_Initialize` when called from the Cython extension module.
- Further experiments in this round:
  - calling GAP_Initialize with static argv from the pyd still crashes;
  - routing through a C shim DLL still crashes when called from the pyd;
  - the identical call from a plain MSVC C DLL loaded by ctypes in the same
    Python process works (GAP init + eval succeed), even with the GIL held;
  - noop/no-gil callbacks, keep-alive of argv bytes, removing the dlopen
    re-globalization hack, rebuilding libgap.dll from the T77 sources, and
    removing/re-adding the DLL-directory registrations did not change the
    crash.
- This leaves a narrow, pyd-specific defect to investigate next: compare the
  import stubs/`libgap.lib` used by the pyd against a freshly generated
  import library from the known-good pre-T91 DLL, and/or test after a clean
  reboot.

### Impact
- Core Sage is usable again (sage.all, CI).  The GAP interface itself remains
  unusable until T91 is finally fixed; Gauss package testing and the GAP-based
  part of the portable launcher verification stay blocked.
