## 91. pexpect GAP interface works; GAP doctest failures down to 3 (2026-12-06, round 48)

### pexpect GAP interface (sage.interfaces.gap) now works
- `sage/interfaces/gap.py` Windows patch was incomplete: the code still added
  `-L <workspace>` because only `self.__use_workspace_cache` was changed but
  the `if` used the constructor argument.  Fixed to test
  `self.__use_workspace_cache`; on Windows workspace cache is now disabled and
  `_gap_command()` appends `-l <native gap root>`.
- `gap.exe` had been killed by a failed relink earlier; it was rebuilt
  (LINK_RC=0) with the fixed shims (access/X_OK fix) after killing a stray
  running gap.exe that locked the output file.
- Result:
      from sage.interfaces.gap import gap; gap('1+1')            -> 2
      gap('SymmetricGroup(3)')  -> SymmetricGroup( [ 1 .. 3 ] )
  (RC=0).  The doctest failures 'Failed to start GAP.' are gone.

### Current GAP doctest status
    sage -t src/sage/libs/gap/util.pyx                      -> All tests passed [24 tests]
    sage -t src/sage/libs/gap/element.pyx                   -> 528 tests, 2 failures
    sage -t src/sage/libs/gap/libgap.pyx                    -> 98 tests,  1 failure
    sage -t src/sage/groups/perm_gps/permgroup_element.pyx  -> 1 failure

Remaining failures:
1. element.pyx `GapElement_Function.__call__`:
   `libgap_exec('echo hello from the shell')` - GAP `Exec()` needs subprocess
   support, which the native build disables (GAP_DISABLE_SUBPROCESS_CODE);
   now raises GAPError 'no method found for Process' instead of printing.
2. element.pyx `GapElement_Function._instancedoc_`: GAP help (`? CyclicGroup`)
   fails with 'WriteLine ... 1st argument is fail' because GAP's help viewer
   cannot find a pager (`PathSystemProgram("less")` -> fail on Windows).
3. libgap.pyx `Gap._construct_matrix`: doctest expects NotImplementedError
   for a Givaro finite field element, but this GAP installation converts it
   ([[ Z(3^2)^6 ]]); environment-dependent expectation.
4. permgroup_element.pyx: `S(gp.Vecsmall(...))` needs the PARI/GP pexpect
   interface (`gp`), which is not working on this native Windows port -
   unrelated to GAP (the GAP parts of this file pass).

### Next steps to close T03
1. Fix GAP help: provide a pager for GAP on Windows (e.g. set PAGER to
   `more`/`more.com`, or set the GAP user preference Pager via sage.g); then
   the `? CyclicGroup` doctest should pass.
2. Exec: either implement enough subprocess support for `Exec()` on Windows,
   or mark this single doctest as a documented Windows limitation (needs a
   feature tag / optional skip).
3. libgap Matrix conversion: check whether upstream GAP 4.16.1 + conda Givaro
   really raises here; if the newer GAP conversion is correct, the doctest is
   stale for this environment - document/adjust.
4. permgroup_element.pyx: the only failure is the `gp` (PARI) interface, not
   GAP; document it as out of T03 scope (or skip with an optional tag).
