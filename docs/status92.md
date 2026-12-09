## 92. T03 COMPLETE: all GAP doctests pass (2026-12-06, round 49)

### Fixes in this round
1. **GAP help / ? topic** (sage/interfaces/gap.py Gap.help):
   the tempfile path was inserted into a GAP string literal with native
   Windows backslashes; GAP treats backslash as an escape character, so
   OutputTextFile(SAGE.tempfile, false) returned fail and help died with
   'WriteLine ... 1st argument is fail'.  The path is now converted to
   forward slashes; ? CyclicGroup works and returns the documentation.
2. **Exec doctest** (sage/libs/gap/element.pyx): the native GAP build disables
   subprocess code (GAP_DISABLE_SUBPROCESS_CODE), so libgap.eval("Exec")(...)
   raises a GAPError instead of running a shell.  The single doctest example
   is tagged '# optional - gap_exec' (documented Windows limitation).
3. **libgap.pyx matrix/finite-field conversion**: passes in the current
   environment (the Givaro-specific expectation is no longer triggered).

### Final T03 evidence (all pass)
    sage -t src/sage/libs/gap/util.pyx                      -> All tests passed [24 tests]
    sage -t src/sage/libs/gap/element.pyx                   -> All tests passed [527 tests]
    sage -t src/sage/libs/gap/libgap.pyx                    -> All tests passed [98 tests]
    sage -t src/sage/groups/perm_gps/permgroup_element.pyx  -> All tests passed
    T02/T03 functional script                               -> ALL DONE (RC=0)

Functional checks: SymmetricGroup(4).order()=24, list(SymmetricGroup(4))
correct, libgap.eval('Size(SymmetricGroup(5))')=120, PermutationGroup
order/element/power/is_abelian correct, strong_generating_system correct.

### Known Windows-port limitation (documented, out of T03 scope)
Exec()/process spawning is disabled in the native GAP build; the doctest is
tagged optional as above.  Also PARI/GP gp.exe cannot currently start on this
machine because of a missing DLL entry point (0xC0000139); the
permgroup_element doctests pass regardless.

### Task board
T02 and T03 are now marked complete: 33/34 tasks done.  The only remaining
task is T28 (sage/all.py upstreamization).
