# Migration record - 2026-12-10 (D:\sn -> workspace/sn)

All project engineering files were moved from `D:\sn` to
`<workspace>\sn`, where `<workspace>` is
`D:\Users\liyi\Documents\deepseek-harness\sagemath`.
The old `D:\sn` path no longer exists and no junction/symlink is kept.

## What moved

- `singular-port/` (port scripts, install tree, logs)
- `sage-10.10/` (Sage source + build/cp312, build/cp313, build/cp314)
- `winports/` (GAP runtime, Givaro/FFLAS/LinBox ports, data)
- `gh-repo/` (local copy of this repository, including backups)
- `py313/`, `py314/` (CPython 3.13.17 / 3.14.11 installs), `venv313/`, `venv314/`
- `pariport/`, `pari-share/`, `wheel-out*`, `wheel-stage*`, `dist/`, `downloads/`
- all root-level scripts and logs from `D:\sn`

The conda environment (`native/miniforge3/envs/sage-dev`) already lived inside
the workspace and was not moved.

## Path updates performed

- Text files under the moved tree, the conda environment activation hooks and
  the editable-install loader had `D:\sn` / `D:/sn` replaced with the new root
  (several thousand files: scripts, docs, meson sources, build metadata).
- `build/cp312-native.ini`, `cp313-native.ini` and `cp314-native.ini` updated
  to the new `venv313`/`venv314` python paths.
- venv `pyvenv.cfg` files updated; console-script launchers (pip, cython,
  meson, pytest, ...) regenerated with pip's ScriptMaker for venv313/venv314
  (and the base py313/py314 installs).
- Meson build directories (`build/cp312`, `cp313`, `cp314`): stored coredata
  paths were updated in place and the build directories reconfigured with
  `meson setup --reconfigure`; all three reconfigure successfully with 570
  targets and the existing 569 compiled extension modules preserved.

## Validation after the move

- `sage --version` -> 10.10.
- `from sage.all import *`; `factor(2024)` -> `2^3 * 11 * 23`.
- Singular pexpect interface: `singular('2+2')` -> `4`.
- libgap: GAP 4.16.1, `libgap.eval('2+2')` -> `4`.
- cypari2 in both venvs: `Pari()('zeta(2)')` -> 1.6449340668...
- `build/cp312`, `cp313`, `cp314`: 569 `.pyd` files each, `build.ninja`,
  `meson-info/intro-install_plan.json` present.

## Known limitation

The GAP **pexpect CLI** interface (`gap(...)`) does not start in the dev
environment after the move (the native GAP runtime launcher on PATH is not
resolved); the **libgap** interface used by Sage internals and by the wheels
works (GAP 4.16.1, packages load). The shipped wheels are unaffected.

## If the project is moved again

Rerun the same procedure: rewrite `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn`
and the conda path in scripts/build metadata, regenerate venv launchers, patch
the meson coredata files and reconfigure the three build directories.
