# Windows packaging / distribution assessment (T66)

English original. Chinese translation: [PACKAGING_ASSESSMENT.zh-CN.md](PACKAGING_ASSESSMENT.zh-CN.md).

## Current state
The port is a working directory layout, not a relocatable package:
- Sage source/build: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10` (editable meson-python build in
  `build/cp312`),
- conda env `sage-dev`: `D:\Users\liyi\...\envs\sage-dev` (~3-4 GB),
- native libraries/tools: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports` (GAP, PARI, MiKTeX, graphviz,
  lrslib, TinyTeX ...),
- external data: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data` (about 11 GB reflexive polytopes),
- port scripts/docs: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port`.
Hard-coded absolute paths are used in `env_sage_dev.bat`, `activate.d` hooks,
the editable loader and several build scripts.

## Options
1. **Portable directory** (recommended short term): copy the three trees
   (Sage build, env, winports subset), rewrite paths with a setup script, and
   ship a launcher (`portable_sage.bat`).  The 4d polytope data can be
   optional/lazy.  This is feasible but produces a multi-GB bundle and needs
   manual path patching.
2. **Installer (Inno Setup / WiX)**: would require relocatable conda env and
   clean dependency manifests; out of scope for this round.
3. **Reinstall-from-source**: no, too slow for users.

## Delivered in this round
- A `portable_sage.bat` launcher that derives its root from its own location,
  sets CONDA/ PATH/MSVC environment and forwards to `sage`.
- This assessment document with the required directory layout and caveats.

## Recommendation
Before real distribution: make `env_sage_dev.bat` and activate.d scripts
path-relative, conda-pack the env (or reinstall from a lock file), bundle only
needed winports tools, and keep data external.  Track as future work.
