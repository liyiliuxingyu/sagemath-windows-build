# T90 - portable bundle: real relocation test and verification integration

English original. Chinese translation: [T90_PORTABLE_VERIFY.zh-CN.md](T90_PORTABLE_VERIFY.zh-CN.md).

## Real relocation test (new bundle root with directory junctions)
A second bundle root was created at `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\portable-test` with junctions
(`sage-10.10`, `native`, `winports`) and a real `singular-port` directory
containing the launcher, the portable layout files and the generated portable
activation script.  The launcher resolved every tree correctly from the new
root:

- bundle root `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\portable-test`, ports dir `...\singular-port`;
- sage root, env root, winports root, data root, activation script all OK;
- `--portable-info` checks: sage-10.10/sage, env/python.exe,
  env/Scripts/sage.exe, winports, data/reflexive_polytopes,
  singular-port install, SINGULAR_BIN, POLYTOPE_DATA_DIR - all OK;
- `SAGE_PORT_DRY_RUN=1 portable_sage.bat --version` printed the correct
  python command line.

## Bundle verification script (new)
`portable/verify_bundle.bat` now bundles the real checks and returns a
PASS/FAIL exit code:
1. dev-checkout launcher `--portable-info` (all paths OK),
2. dev-checkout launcher dry-run (`SAGE_PORT_DRY_RUN=1`),
3. gftables present in both the ports install tree and SAGE_LOCAL,
4. simulated bundle root launcher `--portable-info`,
5. core CI `python ci_check.py check_final`.

Result of the latest run (`portable_bundle_verify.log`): **RESULT: PASS**
(doctor OK, verify_quick OK, check_final OK, gftables OK, both launcher
resolutions OK).

## Known blocker for a real Sage launch from the moved root
In the current machine state, importing `sage.libs.gap` crashes with
0xC0000005 (also in the normal dev checkout, so it is not a relocation issue;
the core CI still passes).  Because `sage.cli` imports sage.all, the real
`portable_sage.bat --version` run from the simulated root is blocked by this
GAP/libgap regression.  It is tracked as T91 for the next round; the bundle
verification script above deliberately avoids that import and verifies
everything else.
