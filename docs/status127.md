## 127. T90 complete: portable bundle real relocation test + verification script

### Real relocation test
- A second bundle root D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\portable-test was created with directory
  junctions (sage-10.10, native, winports) and a real singular-port directory
  holding the launcher, layout files and the generated portable activation
  script.
- `portable_sage.bat --portable-info` from the new root resolved every tree
  correctly (sage, env, winports, data, activation, singular-port install,
  SINGULAR_BIN, POLYTOPE_DATA_DIR); SAGE_PORT_DRY_RUN=1 printed the correct
  python command.

### Verification integration
- New portable/verify_bundle.bat: dev launcher info + dry-run, gftables
  checks (ports install tree and SAGE_LOCAL), simulated-root launcher info,
  and core CI check_final; returns PASS/FAIL.
- Latest run: RESULT: PASS (doctor OK, verify_quick OK, check_final OK,
  gftables OK, both launcher resolutions OK).

### Known blocker
- In the current machine state, importing sage.libs.gap crashes with
  0xC0000005 (also in the dev checkout; core CI still passes).  Because
  sage.cli imports sage.all, a real `portable_sage.bat --version` from the
  moved root is blocked by this GAP/libgap regression.  Tracked as the new
  task T91; the verification script avoids that import and verifies the rest.
