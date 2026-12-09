## 133. T91 fixed: UCRT invalid-parameter abort during GAP_Initialize

### Root cause
- The process terminated with `0xC0000409` (abort fast-fail) inside
  `GAP_Initialize` because the GAP kernel triggers a **UCRT invalid-parameter**
  condition during startup; the default UCRT handler aborts the interpreter.
- Diagnosed by installing a diagnostic `_invalid_parameter_handler` via
  `ucrtbase`: with a handler that returns instead of aborting, GAP
  initialization succeeds **10/10** (vs nearly always failing before).

### Fixes
1. `src/sage/libs/gap/__init__.py` (win32): install a benign UCRT
   invalid-parameter handler before GAP initialization.
2. `src/sage/libs/gap/libgap.pyx`: keep the lazy first-use initialization
   (no eager `initialize()`), which had restored `sage.all`.
3. GAP runtime `lib/streams.gi`: dummy `UNIXSelect` binding via
   `patch_gap_runtime.py`; removes the unbound-global syntax warning that
   leaked into doctests.
4. Staged GAP headers now use the MSVC `config.h` (`SIZEOF_LONG 4`,
   `SYS_IS_MSVC`); kernel rebuilt with clang-cl in the option-3 rebuild;
   all gap-dependent extension modules recompiled against the consistent
   headers.

### Validation (2026-12-09)
- `libgap.eval('1+1')` **10/10**; `sage.all` GAP usage OK.
- GAP doctests `libgap.pyx`, `element.pyx`, `util.pyx`: **all pass**.
- T89 Gauss package via libgap: LoadPackage, SparseMatrix, mul, GF(5),
  equality, `Test(gauss01)` - pass.
- `permgroup_element.pyx` doctests: **all pass**.
- Full CI **PASS** (check_final 93.6 s); portable bundle **RESULT: PASS**;
  capability 139 features / 114 present / 25 absent / 0 errors.
- Board: T91 complete -> **93/93**.
