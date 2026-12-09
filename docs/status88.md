## 88. GAP error-handling crash narrowed (2026-12-06, round 45)

### Doctest harness crash analysis
`sage -t <file>` still aborts, but the crash point moved after fixing the
first trigger, and the remaining failure is now precisely characterised:

- `sage -t src/sage/libs/gap/util.pyx` crashed first in the doctest display
  hook: `hasattr(gap_element, '_rich_repr_')` calls GapElement.__getattr__,
  which used to evaluate the undefined name in GAP and thus entered the
  GAP error/longjmp path during a plain Python attribute probe.
- Fix (Sage source, element.pyx): `GapElement.__getattr__` now first checks
  that the name is a syntactically valid GAP identifier and that
  `GAP_ValueGlobalVariable(name) != 0` (ValAutoGVar returns 0 for unbound
  variables without raising); only then it evaluates the name.  This avoids
  the GAP error path for ordinary attribute probing.
- With that fix the doctest got to the `gap_eval` docstring test
  `libgap.eval('Complex Field with 53 bits of precision;')`, which produces
  *several* GAP read errors in one GAP_EvalString call.  That still crashes
  (0xC0000028) inside GAP's error handling.

### Minimal reproductions of the remaining GAP error-path bug
- `libgap.eval('1/0;')`   -> GAP error reported, error handler runs twice,
  returns None (no crash, but the exception is swallowed).
- `libgap.eval('Error("boom");')` -> error handler runs, then crash
  (0xC0000028 after the handler's last statement).
- `libgap.eval('Complex Field with 53 bits of precision;')` -> crash
  (multiple read errors in one GAP_EvalString).

The crash happens after Sage's `error_handler` (util.pyx) has completed:
the handler runs `GAP_EnterStack`, closes/creates the ERROR_OUTPUT stream
with nested GAP_EvalString calls, extracts the message and restores the
Python exception, then GAP resumes its error-unwinding (GAP_THROW /
longjmp back into the Cython GAP_Enter frame).  That last step is where the
native build fails.

### Things ruled out / changed in this round
- setjmp/longjmp ABI: the GAP objects used clang, which may emit
  __builtin_setjmp with a layout incompatible with the MSVC _setjmp buffers
  written by the cl-compiled extension modules.  The native compat header
  now forces `setjmp -> _setjmp` and `longjmp -> _longjmp`; all kernel
  objects that use trycatch/setjmp (error.c, funcs.c, gap.c, gasman.c,
  intrprtr.c, io.c, profile.c, read.c, stats.c, streams.c, tracing.c,
  trycatch.c) plus libgap-api.c were rebuilt and libgap.dll/gap.exe relinked.
  This did NOT remove the crash, so the jmp_buf layout is probably fine;
  but the change is kept because it guarantees the MSVC CRT pair is used.
- The dllimport data-symbol fixes from round 44 remain in place.

### State
- T02: complete (all GAP extension modules rebuilt and functional).
- T03: functional paths work (permutation groups, libgap values, printing,
  iteration, strong_generating_system), but `sage -t` doctests still abort
  on GAP-error tests.  The remaining work is exactly the GAP error path in
  the libgap API (nested GAP evaluation inside the error callback +
  longjmp unwinding).
- Regression after the getattr patch: T02/T03 functional script still fully
  passes (libgap arithmetic/lists/GF/SymmetricGroup, Sage PermutationGroup
  order/element/power/is_abelian).

### Next steps
1. Debug the GAP_THROW longjmp / error callback nesting: e.g. compare with a
   small C harness using libgap.lib (cl) and GAP_Enter + GAP_EvalString on
   the multi-error string; add prints in GAP_THROW/FuncJUMP_TO_CATCH.
2. Consider avoiding nested GAP evaluation inside `error_handler` (e.g.
   pre-create/clone the ERROR_OUTPUT stream differently on Windows) if the
   nested read of `_close_error_output_cmd` inside a broken reader state is
   the trigger.
3. Then rerun `sage -t` for sage/libs/gap/{util,element,libgap}.pyx and the
   permutation-group modules to close T03.
