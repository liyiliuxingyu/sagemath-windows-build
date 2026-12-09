## 89. GAP error handling fixed; sage.libs.gap doctests pass (2026-12-06, round 46)

### Root cause
The native GAP build was compiled with clang-cl, but the `gap_msvc_compat.h`
force-included header contained

    #define _longjmp longjmp
    #define _setjmp setjmp

which cancels the MSVC `setjmp.h` mapping (`setjmp -> _setjmp`).  The result
was a mismatch between the jmp_buf written by `setjmp` and the one read by
`longjmp` in GAP_THROW: GAP errors either crashed (0xC0000028 / access
violation) after the error callback returned, or (for the first error of a
call) were swallowed.  Round 45's attempt to force `setjmp -> _setjmp`
instead caused `_longjmp` link errors because UCRT has no `_longjmp` import.

Final fix: remove the setjmp/longjmp overrides entirely and let the MSVC CRT
headers define the pair (`setjmp -> _setjmp`, `longjmp` UCRT).  All GAP
objects that use trycatch/setjmp were recompiled (error.c, funcs.c, gap.c,
gasman.c, intrprtr.c, io.c, profile.c, read.c, stats.c, streams.c, tracing.c,
trycatch.c) plus libgap-api.c, and libgap.dll was relinked.

### Result: GAP errors now work through libgap
    libgap.eval('Error("boom");')   -> raises GAPError: Error, boom
    libgap.eval('1/0;')              -> raises GAPError: divisor must not be zero
    libgap.eval('[1,2][5];')         -> raises GAPError: List Element ...
    libgap.eval('Complex Field with 53 bits of precision;')
                                     -> raises GAPError with the multi-error message
(these used to crash the process)

### sage.libs.gap doctests
    sage -t src/sage/libs/gap/util.pyx  ->  All tests passed!  [24 tests, 7.83s]

### Remaining T03 items
- `sage -t src/sage/libs/gap/element.pyx` crashes with 0xC0000409
  (STATUS_STACK_BUFFER_OVERRUN / fastfail) at some later test - the first
  part of the file runs fine.  Likely a stack cookie or C-level stack
  overflow in one specific doctest; to be narrowed down next.
- `sage -t src/sage/libs/gap/libgap.pyx` and
  `sage -t src/sage/groups/perm_gps/permgroup_element.pyx` now only fail
  in doctests that use the old **pexpect** GAP interface
  (`sage.interfaces.gap`).  That interface builds a command with
  `-L <workspace>` (saved GAP workspace), which the native GAP build does
  not support; it also does not pass `-l <gap root>`.  Next: patch
  sage/interfaces/gap.py for Windows (no workspace cache, pass native root,
  use native gap.exe) and rerun.

### Regression
T02/T03 functional script still fully passes after the change:
libgap 1+2=3, 2^10=1024, Factorial(10), lists, GF(5), SymmetricGroup(4),
Size=24, IsPermGroup, String; Sage PermutationGroup order/element/power/
is_abelian, S4 order 24.
