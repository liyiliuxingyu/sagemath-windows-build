## 90. GAP doctest crashes fixed; only pexpect-GAP failures remain (2026-12-06, round 47)

### Fixed: crash in GAP's file/executable helpers (0xC0000409)
`libgap.eval('IsExecutableFile("C:/Windows/System32/cmd.exe")')` crashed
with 0xC0000409.  Root cause: GAP's `SyIsExecutableFile()` calls
`access(name, X_OK)`, and our POSIX shim forwarded X_OK (1) to MSVC's
`_access()`.  `_access()` does not accept X_OK, so the MSVC invalid-parameter
handler invoked fastfail (0xC0000409), killing the process.
Fix (D:/sn/winports/gap-msvc/src/shims.c): the `access()` shim now drops the
X_OK bit (Windows has no execute bit) and checks existence instead.
After rebuilding shims.c and relinking libgap.dll:
    PathSystemProgram("cmd.exe") -> works
    DirectoryCurrent()           -> works
    Exec("echo hello")           -> raises GAPError (no subprocess support), no crash

### Doctest status (all crashes gone)
    sage -t src/sage/libs/gap/util.pyx                  -> ALL TESTS PASSED [24 tests]
    sage -t src/sage/libs/gap/element.pyx               -> 2 failed (both 'Failed to start GAP', pexpect)
    sage -t src/sage/libs/gap/libgap.pyx                -> 2 failed (both 'Failed to start GAP', pexpect)
    sage -t src/sage/groups/perm_gps/permgroup_element.pyx -> 3 failed (all pexpect)
Previously element.pyx crashed the whole process; now it completes.

### Remaining failure: pexpect GAP interface
All remaining doctest failures come from `sage.interfaces.gap.Gap` (the old
pexpect interface, e.g. `gap('10')`).  Changes made:
- sage/interfaces/gap.py: on Windows no workspace cache (`-L` removed) and
  `_gap_command()` appends `-l <native gap root>`; native gap.exe is found on
  PATH.
- Native gap.exe itself works with the exact command line when driven through
  pipes (tested with subprocess: RC=0, prints 'gap> ' prompt, reads commands,
  sage.g loads with two harmless errors 'no support for dynamic loading').
- But under Sage's pexpect/WindowsSpawn (ConPTY), the process reports EOF
  right after the first command is sent ('Gap crashed or quit executing
  ...'), so expect._start fails with 'Failed to start GAP.'.

### Next steps
1. Investigate WindowsSpawn/ConPTY + native gap.exe: capture the raw ConPTY
   output and exit status; possibly gap.exe exits because it does not see a
   console on stdin/stdout under this ConPTY setup (or because of the -p
   protocol output).  If it can be made to work, all remaining GAP doctest
   failures disappear.
2. Alternative if pexpect cannot work: mark the few pexpect-GAP doctests with
   a Windows-absent feature tag (e.g. `# optional - gap_pexpect`, feature
   registered as unavailable on Windows) so that the GAP test files pass on
   this port, and document the pexpect interface as unsupported.
