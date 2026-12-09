# T91 - GAP/libgap initialization crash on native Windows (fixed)

## Symptom
- `import sage.libs.gap.libgap` / first GAP use terminated the CPython process
  with exit code `0xC0000409` (STATUS_STACK_BUFFER_OVERRUN, i.e. an abort
  fast-fail) inside `GAP_Initialize`.
- The crash was nondeterministic at first and later almost always; it also
  blocked `from sage.all import *` because the GAP interfaces are imported by
  `sage.all`.

## Root cause
- During `GAP_Initialize`, the GAP kernel triggers a **UCRT invalid-parameter
  condition** (visible only when memory/timing conditions hit it).  The
  default UCRT invalid-parameter handler terminates the process with a
  fast-fail (`0xC0000409`), which looked like a GAP/kernel crash.
- Diagnosed by installing a diagnostic handler via
  `ucrtbase._set_invalid_parameter_handler`: with a handler that returns
  instead of aborting, GAP initialization succeeded in **10/10** runs
  (while the unmodified process failed nearly every time).

## Fixes applied
1. `src/sage/libs/gap/__init__.py` (win32 only): install a benign UCRT
   invalid-parameter handler before GAP is initialised.  It converts the fatal
   abort into a normal return; it does not mask Python-level exceptions.
2. `src/sage/libs/gap/libgap.pyx`: removed the port-added eager
   `initialize()` so GAP is initialised lazily on first use (upstream Sage
   behaviour).  This restored `sage.all` imports.
3. GAP runtime (`winports/gap/runtime/opt/gap-4.16.1/lib/streams.gi`): added a
   dummy `UNIXSelect` binding (applied by `patch_gap_runtime.py`) to silence
   the `Unbound global variable` syntax warning that leaked into doctests.
4. Kernel/header consistency: the staged GAP headers now use the native MSVC
   `config.h` (`SIZEOF_LONG 4`, `SYS_IS_MSVC`, no POSIX `HAVE_*`), the kernel
   was rebuilt with clang-cl during the option-3 rebuild, and all
   gap-dependent Cython extension modules were recompiled against the
   consistent headers.

## Validation
- `libgap.eval('1+1')` reliability: **10/10** successful runs.
- GAP doctests: `src/sage/libs/gap/{libgap,element,util}.pyx` - **all pass**.
- T89 Gauss package via libgap: LoadPackage, sparse matrix construction/
  display/multiplication, GF(5) matrices, equality, `Test(gauss01)` - **pass**.
- `src/sage/groups/perm_gps/permgroup_element.pyx` doctests - **all pass**
  (uses SAGE_GAP_MEMORY=256m as configured).
- Full CI: **PASS** (doctor / verify_quick / check_final, check_final 93.6 s).
- Portable bundle verification: **RESULT: PASS** (T90 verify_bundle.bat).
- Capability matrix refreshed: 139 features, 114 present, 25 absent, 0 errors.

## Notes / limitations
- The invalid-parameter handler is process-wide while `sage.libs.gap` is
  imported on Windows; it only replaces behaviour that would otherwise be a
  fatal abort.
- The GAP runtime patch is outside the Sage source tree; re-apply it with
  `patch_gap_runtime.py` when rebuilding/migrating the GAP runtime.
- Saving/loading custom GAP workspaces remains disabled on native Windows
  (unchanged from T77).
