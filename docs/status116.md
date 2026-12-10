## 116. Round 11: T80 (portable bundle) complete

### Deliverables (packager subagent; new files only)
- `portable/setup_portable.py`: generate/stage/inspect/manifest/verify workflow.
  It generates a root-relative `env_sage_dev.portable.bat` from
  `env_sage_dev.bat`, generates `*.portable.bat` for the activate.d hooks
  (`zz_offline_tools`, `zz_singular_cli`), patches the editable loader's
  absolute build path and the meson intro install plan (backups
  `*.portable-orig`), and writes a package manifest (373 conda + 265 pip
  packages, `@EXPLICIT`).
- `portable_sage.bat` rewritten: derives `BUNDLE_ROOT` from `%~dp0`, reads
  `portable/layout.local.txt` (dev machine) or `layout.txt` (bundle),
  detects env/sage/winports/data, and runs
  `%CONDA_PREFIX%\python.exe -m sage.cli` (bypassing 34/108 console-script
  exe files with absolute embedded shebangs).  Supports `--portable-info`,
  `SAGE_PORT_DRY_RUN` and `SAGE_PORT_*` overrides.
- `PORTABLE_BUNDLE.md` + `.zh-CN.md`: layout, robocopy copy steps, path
  rewrite table, verification steps, data externalisation (10.8 GB not in
  bundle), manifest/conda-pack notes, limitations.
- Evidence: `portable/generated/`, `portable/manifest/`,
  `portable/inventory_source.json`, `portable/verify_portable_sim.ps1`,
  `portable_sim_verify.log`.

### Verification (as reported by the subagent)
1. Simulated bundle in `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\portable-sim` (stub python/Sage tree,
   editable loader and install plan with real absolute paths): stage
   succeeds, patches applied, launcher dry-run resolves every root inside the
   bundle and runs `...\env\sage-dev\python.exe -m sage.cli`.
2. Moving the whole bundle to `second\deeper\bundle` resolves the new paths
   and does not reuse the old ones.
3. `setup_portable.py verify` -> RESULT: PASS; planting
   `layout.local.txt` correctly FAILs.
4. Real dev tree read-only checks: `portable_sage.bat --portable-info` all
   OK; `--version` prints 10.10 and exits 0.

### Caveats
- env size is ~11.84 GB (bundle ~23 GB with data core packages).
- Console-script exe files cannot be relocated; the launcher uses
  `python -m` instead.
- meson rebuild is not supported after moving the bundle.
- Do not ship `portable/layout.local.txt` inside a bundle.
