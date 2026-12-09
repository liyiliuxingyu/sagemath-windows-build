## 94. T33/T34 done; T35 root cause fixed (GAP memory) (2026-12-06, round 65)

### T33 COMPLETE - PARI/GP interface
- gp.exe (conda GCC build) failed with 0xC0000139 because it imports GCC
  TLS symbols from libpari, while the env libpari.dll is the MSVC build used
  by the Sage Cython modules.
- Created isolated dir D:/sn/winports/pari-gcc with gp.exe + GCC libpari
  (libpari-gmp-tls.dll copied to libpari.dll) + libgcc_s_seh-1,
  libwinpthread-1, libgmp-10.  `gp.exe --version` RC=0.
- sage/interfaces/gp.py: on Windows use that gp.exe (SAGE_GP_COMMAND
  overridable); GP only prints its prompt on a terminal, so added
  ConPTYSpawn (pywinpty ConPTY, pexpect-compatible) to
  sage/interfaces/sagespawn.py, selected in Expect._start via _use_conpty;
  Gp._use_conpty = True.
- Evidence: gp('2+2')=4, gp('factor(10)')=[2, 1; 5, 1];
  `sage -t --serial src/sage/interfaces/gp.py` -> All tests passed.

### T34 COMPLETE - sage.features enumeration
- meson-python editable install gives a virtual `sage.features.__path__`
  that pkgutil cannot scan, so all_features() returned 0 (optional tags and
  capability inventory silently broken).
- sage/features/all.py now falls back to enumerating SAGE_SRC/sage/features.
- Evidence: all_features() returns 139 features; feature_inventory.py:
  total 138, present 100, missing 36, errors 2 (old snapshot 76/62).

### T35 (in progress) - doctest regression with feature detection enabled
- Side effect of T34: `# needs ...` doctests now actually run.  That exposed
  a crash in permgroup_element.pyx (0xC0000005).
- Root cause: libgap initialises GAP with `-m 64m`; computations such as
  `libgap.eval('PGU(8,2)')` exceed the 64 MB workspace and the MSVC build
  crashes with an access violation instead of raising a clean GAP out-of-
  memory error.
- Fix (mitigation): sage/env.py now defaults SAGE_GAP_MEMORY to 256m on
  Windows (still overridable).  `libgap.eval('PGU(8,2)')` works with the
  default, and `sage -t --serial
  src/sage/groups/perm_gps/permgroup_element.pyx` -> All tests passed.
- Follow-up (remaining): the GAP out-of-memory path itself still crashes
  instead of raising GAPError; to be investigated separately.
- Running now: util/element/libgap/gap-interface doctests with the fixed
  feature detection and memory default.
