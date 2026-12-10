# Portable (relocatable) Windows SageMath bundle (T80)

English original. Chinese translation: [PORTABLE_BUNDLE.zh-CN.md](PORTABLE_BUNDLE.zh-CN.md).

Status: **T80 implemented and verified on 2026-12-08** (path-relative launcher,
root-relative activation scripts, bundle-internal path patching, dependency
manifests, simulated relocation verification).  This supersedes the T66 partial
delivery described in [PACKAGING_ASSESSMENT.md](PACKAGING_ASSESSMENT.md): the
launcher is now fully root-relative and the absolute paths in
`env_sage_dev.bat`, the `activate.d` hooks and the meson-python editable install
are rewritten by a script instead of being carried along.

The bundle is a *directory tree*, not an installer.  It is relocated by copying
the tree to another absolute path; every path used at run time is then derived
from the location of `portable_sage.bat` or from the optional layout file.

## 1. Delivered files

| File | Purpose |
| --- | --- |
| `portable_sage.bat` | Relocatable launcher: derives the bundle root, activates the env, runs Sage. Also `--portable-info`. |
| `portable/setup_portable.py` | Generator / stager / verifier. Subcommands: `generate`, `stage`, `inspect`, `manifest`, `verify`. Never modifies the development originals. |
| `portable/verify_portable_sim.ps1` | Reproduction script for the verification record in section 9. |
| `portable/generated/` | Reference output of `generate`: `env_sage_dev.portable.bat`, `activate.d/*.portable.bat`, `layout.txt`, `inventory.json`. |
| `portable/layout.local.txt` | Developer-local layout override (absolute paths, **must not be shipped**). |
| `portable/manifest/` | Snapshot of the env dependency manifest (373 conda packages, 265 pip packages at generation time). |
| `portable/inventory_source.json` | Snapshot of the hard-coded path inventory of the source trees. |
| `portable_sim_verify.log` | Full output of the simulated relocation verification. |
| `PORTABLE_BUNDLE.md`, `PORTABLE_BUNDLE.zh-CN.md` | This document (English / Chinese). |

## 2. Bundle layout

```
<bundle-root>\                              (BUNDLE_ROOT)
├─ portable_sage.bat                        launcher, copied by stage
├─ env_sage_dev.portable.bat                root-relative activation, copied by stage
├─ sage-10.10\                              Sage source tree incl. build\cp312
│   └─ build\cp312\                         meson editable build (.pyd files, meson-info)
├─ env\sage-dev\                            relocated conda environment
│   ├─ python.exe
│   ├─ Scripts\
│   ├─ Library\
│   └─ etc\conda\activate.d\                *.portable.bat hooks installed by stage
├─ winports\                                external native tools (subset)
│   ├─ gap\  gap-msvc\                      GAP runtime + Windows shim
│   ├─ graphviz\ tex-alt\ ffmpeg\ imagemagick\ jmol\   optional tools
│   ├─ ecl\  pkgs\maxima\ maxima\           Maxima runtime
│   └─ …
├─ singular-port\                           this port tree
│   ├─ install\                             Singular/factory headers+libs (0.06 GB)
│   ├─ portable\                            setup_portable.py, layout.txt, manifest\
│   └─ portable_sage.bat
├─ data\                                    OPTIONAL external 4d polytope data
│   └─ reflexive_polytopes\                 (10.8 GB at the source location)
└─ tmp\                                     short temp dir used by MSVC distutils
```

The default layout is described in `<bundle>\singular-port\portable\layout.txt`:

```
SAGE=sage-10.10
ENV=env\sage-dev
WINPORTS=winports
DATA=data
```

Values are relative to the bundle root; absolute drive paths are accepted too
(e.g. `DATA=D:\sage-data`).  Environment variables override the layout file:
`SAGE_PORT_SAGE_ROOT`, `SAGE_PORT_ENV_ROOT`, `SAGE_PORT_WINPORTS_ROOT`,
`SAGE_PORT_DATA_ROOT`.

A developer checkout uses `portable\layout.local.txt` instead of editing the
generated `layout.txt`; `stage` never copies `layout.local.txt` into a bundle and
`verify` fails if it is found inside one.

## 3. Measured sizes (2026-12-08)

| Tree | Size | Required at run time? |
| --- | --- | --- |
| conda env `sage-dev` | 11.84 GB measured (still growing in parallel tasks) | yes |
| `sage-10.10` source + editable build | 4.89 GB | yes |
| `winports\gap` | 3.06 GB | yes (GAP interface) |
| `winports\tex-alt` (MiKTeX portable) | 1.35 GB | only for LaTeX/PDF docs |
| `winports\jmol` | 0.47 GB | only for 3D viewer |
| `winports\ffmpeg` | 0.43 GB | only for animations |
| `winports\imagemagick` | 0.41 GB | only for plotting conversions |
| `winports\graphviz` | 0.18 GB | yes for graph plotting |
| `winports\pkgs\maxima` | 0.16 GB | yes for Maxima interface |
| `winports\gap-msvc` | 0.14 GB | yes (GAP loader shim) |
| `winports\ecl` + `pari-gcc` + others | < 0.1 GB | yes / small |
| `singular-port\install` | 0.06 GB | yes (Singular CLI resources) |
| `winports\sage-data\reflexive_polytopes` | **10.8 GB** | no – keep external |

Core bundle without the polytope data: **≈ 23 GB** (env + Sage + required
winports subset + port tree).  With data copied inside: **≈ 34 GB**.  Use a
short bundle root (e.g. `D:\sage-bundle`) – this also keeps `MAX_PATH` problems
away; the portable hooks point `TMP`/`TEMP` at `<bundle>\tmp`.

## 4. Building a bundle

All commands are `cmd.exe` commands; run them on the machine that has the
working development tree.

### 4.1 Copy the four trees (robocopy)

```bat
set "BUNDLE=D:\sage-bundle"

REM 1. Sage source tree with the editable meson build (4.89 GB)
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10" "%BUNDLE%\sage-10.10" /E /XD .git .pytest_cache __pycache__ /XF *.pyc /NFL /NDL /NP

REM 2. conda environment (11.8+ GB).  Stop all Sage/conda/python processes first.
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev" "%BUNDLE%\env\sage-dev" /E /NFL /NDL /NP

REM 3. required winports subset
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap"      "%BUNDLE%\winports\gap"      /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc" "%BUNDLE%\winports\gap-msvc" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz" "%BUNDLE%\winports\graphviz" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl"      "%BUNDLE%\winports\ecl"      /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima" "%BUNDLE%\winports\pkgs\maxima" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\maxima"   "%BUNDLE%\winports\maxima"   /E /NFL /NDL /NP
copy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\maxima_loader.lisp" "%BUNDLE%\winports\" >nul
REM optional tools (only if needed):
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt"     "%BUNDLE%\winports\tex-alt"     /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg"      "%BUNDLE%\winports\ffmpeg"      /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\imagemagick" "%BUNDLE%\winports\imagemagick" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\jmol"        "%BUNDLE%\winports\jmol"        /E /NFL /NDL /NP

REM 4. port tree (skip logs, temp dirs, local dev overrides and caches)
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port" "%BUNDLE%\singular-port" /E /XD _tmp __pycache__ docs_build doctest_baseline_logs portable\generated /XF layout.local.txt /NFL /NDL /NP

mkdir "%BUNDLE%\tmp" 2>nul
```

Notes:

* Do **not** copy `portable\layout.local.txt` and do **not** copy the
  `portable\generated` reference output – `stage` regenerates it.
* If the polytope data is needed, either copy it into `%BUNDLE%\data` or keep it
  outside and set `DATA=..\sage-data` in `layout.txt` / `SAGE_PORT_DATA_ROOT`.
* The copy step is a plain file copy; it does not rewrite any paths yet.

### 4.2 Generate the portable scripts and stage them into the bundle

Run `stage` **after** the copy.  Any Python 3.9+ works; using the copied env
python is fine:

```bat
"%BUNDLE%\env\sage-dev\python.exe" "%BUNDLE%\singular-port\portable\setup_portable.py" ^
    stage --bundle-root "%BUNDLE%"
```

What `stage` does (all paths are computed from `--bundle-root`):

1. reads the development `env_sage_dev.bat` and writes
   `<bundle>\singular-port\env_sage_dev.portable.bat`: the hard-coded
   `CONDA_PREFIX`/`CONDA_PYTHON_EXE`/vcvars lines are replaced by root-relative
   logic and auto-detection;
2. rewrites the two hooks that contain absolute paths,
   `zz_offline_tools.bat` and `zz_singular_cli.bat`, into
   `<env>\etc\conda\activate.d\*.portable.bat`; the originals are renamed to
   `*.bat.disabled` (content preserved, only the file suffix changes);
3. copies the launcher `portable_sage.bat`, the activation script,
   `portable\layout.txt` and `setup_portable.py` into the bundle's port tree;
4. patches `<env>\Lib\site-packages\_sagemath_editable_loader.py` so that the
   embedded build path `…\sage-10.10\build\cp312` points at the bundle
   (backup: `*.portable-orig`);
5. patches `<sage>\build\cp312\meson-info\intro-install_plan.json`: all 4332
   absolute source/build paths are rewritten to the bundle location (backup:
   `*.portable-orig`).  This is what makes the editable Sage installation
   import from the new location;
6. writes `<ports>\portable\manifest\`: `conda_manifest.txt`,
   `conda_explicit.txt`, `pip_manifest.txt`, `manifest_report.json`;
7. writes `stage_report.json` listing every action.

`stage` is idempotent: re-running it refreshes the generated scripts, keeps the
`*.disabled` hooks, and never overwrites the existing `*.portable-orig`
backups.  Use `--force` to overwrite staged scripts.

### 4.3 Verify the bundle

```bat
set "BUNDLE=D:\sage-bundle"

REM structural check: required files present, no absolute source path left
"%BUNDLE%\env\sage-dev\python.exe" "%BUNDLE%\singular-port\portable\setup_portable.py" ^
    verify --bundle-root "%BUNDLE%"

REM show what the launcher resolves (no Sage run)
"%BUNDLE%\singular-port\portable_sage.bat" --portable-info

REM smoke tests
"%BUNDLE%\singular-port\portable_sage.bat" --version
"%BUNDLE%\singular-port\portable_sage.bat" -c "print(factor(2024)); print(Integers(7)(3)^100)"
"%BUNDLE%\singular-port\portable_sage.bat" -t path\to\a_test.py
```

Expected: `verify` prints `RESULT: PASS`; `--portable-info` prints the bundle
paths and `OK` for `sage-10.10\sage`, `env\python.exe`, `winports`,
`singular-port install`, `SINGULAR_BIN` and `POLYTOPE_DATA_DIR`;
`--version` prints `SageMath version 10.10 …` (Sage prints just `10.10` on this
port).

## 5. Launcher reference

```bat
portable_sage.bat [sage options]
portable_sage.bat --portable-info      : print resolved roots + existence checks
```

Resolution order: `SAGE_PORT_*` environment variable → `portable\layout.local.txt`
→ `portable\layout.txt` → bundle probe (`env\sage-dev`,
`envs\sage-dev`, `native\miniforge3\envs\sage-dev`) → nothing (error 2).

Options and behaviour:

* The launcher does **not** `cd` into the Sage tree: relative paths on the
  command line are resolved against the caller's current directory.
* It calls `%CONDA_PREFIX%\python.exe -m sage.cli %*` instead of
  `sage.exe`.  Every pip/distlib console-script `*.exe` (including
  `Scripts\sage.exe`) embeds the absolute interpreter path in its appended
  shebang and cannot be relocated; the Python module entry point is identical
  and relocation-safe.
* `SAGE_PORT_VERBOSE=1` shows the hidden activation output;
  `SAGE_PORT_DRY_RUN=1` prints the command line instead of running Sage.
* Exit code: 0 from Sage, 2 if the env cannot be resolved.

## 6. Path rewriting rules

`setup_portable.py` replaces source-machine prefixes with batch variables in
all generated scripts (ordered longest-prefix-first; forward-slash variants are
kept):

| Source prefix | Portable replacement | Where |
| --- | --- | --- |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10` | `%SAGE_PORTABLE_SAGE_ROOT%` | hooks, activation |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports` | `%SAGE_PORTABLE_WINPORTS_ROOT%` | hooks |
| `D:/sn/winports` (forward slashes, Lisp paths) | `%SAGE_PORTABLE_WINPORTS_FWD%` | Maxima hooks |
| `D:\Users\…\envs\sage-dev` | `%CONDA_PREFIX%` | `zz_singular_cli.bat`, activation |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port` | `%SAGE_PORTABLE_PORTS_ROOT%` | `zz_singular_cli.bat` |
| `D:\t` (short MSVC temp) | `%SAGE_PORTABLE_TMP%` | `zz_offline_tools.bat` |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes` | `%SAGE_PORTABLE_DATA_ROOT%\reflexive_polytopes` (override via `POLYTOPE_DATA_DIR`) | `zz_offline_tools.bat` |

The variables are defined once by `env_sage_dev.portable.bat` from its own
location (`%~dp0` → ports dir → bundle root).  Staged hooks also contain a
fallback that reconstructs them from `%CONDA_PREFIX%\..\..` so that a plain
`conda activate` of a default-layout bundle still works.

Hard-coded references found in the source trees (see `portable/inventory_source.json`):

| Location | Count / content | Handled by |
| --- | --- | --- |
| `env_sage_dev.bat` | CONDA_PREFIX, CONDA_PYTHON_EXE, vcvars64 path | regenerated activation script |
| `env\etc\conda\activate.d\zz_offline_tools.bat` | 7 winports/sage paths + `D:\t` | `zz_offline_tools.portable.bat` |
| `env\etc\conda\activate.d\zz_singular_cli.bat` | env python + port install paths | `zz_singular_cli.portable.bat` |
| standard conda hooks (flang, openssl, pkg-config, libxml2) | already relative to `CONDA_PREFIX` | left untouched |
| `_sagemath_editable_loader.py` | 1 embedded build path | patched by stage |
| `build\cp312\meson-info\intro-install_plan.json` | 4332 absolute paths (1.04 MB) | patched by stage |
| `Scripts\*.exe` console scripts | 34 of 108 exe files embed an absolute shebang (count grows with pip installs) | **not patched** – use the launcher / `python -m …` |
| `*.pth` files | no absolute paths | not needed |

## 7. Data externalization

The 4d reflexive-polytope data (10.8 GB) is deliberately not part of the core
bundle.  Three supported patterns:

1. **Inside the bundle** (simplest, +10.8 GB): copy
   `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes` to
   `<bundle>\data\reflexive_polytopes`; nothing else to do.
2. **Next to the bundle** (recommended for distribution): copy the data to
   `D:\sage-data\reflexive_polytopes` and set `DATA=..\sage-data` in
   `<bundle>\singular-port\portable\layout.txt`.  The bundle stays relocatable
   as long as the sibling stays where it is.
3. **Already installed elsewhere**: set `SAGE_PORT_DATA_ROOT` (or
   `POLYTOPE_DATA_DIR` directly) before launching, e.g.
   `set SAGE_PORT_DATA_ROOT=D:\data\sage-data`.

Without the data, Sage works normally; only polytope-reflexive database
features fail with a "data not found" error.

## 8. Dependency manifests and conda-pack

`portable/manifest/` contains:

* `conda_manifest.txt` – 373 packages (name, version, build, channel, subdir,
  exact URL), parsed from `env\conda-meta` without invoking conda/mamba;
* `conda_explicit.txt` – an `@EXPLICIT` spec usable by a downstream user with
  `conda create -p <dir> --file conda_explicit.txt` (conda/mamba is not used by
  this project itself);
* `pip_manifest.txt` – 265 pip-installed distribution names and versions;
* `manifest_report.json` – counts.

This is a *record*, not a rebuilding mechanism: the actual bundle ships the
copied env.  For future production packaging the recommended upgrade path is
`conda-pack` (`pip install conda-pack`, allowed by this project's rules) followed
by `conda-unpack` in the target directory: it repairs binary-embedded prefixes
that a plain file copy cannot.  The current bundle intentionally avoids calling
conda-pack so that it can be produced on a machine without network/conda
installations; `setup_portable.py` instead patches the two text-based path
carriers (editable loader, meson install plan) and the launcher avoids the
console-script shims.

## 9. Verification record (2026-12-08)

Reproduction script: `portable\verify_portable_sim.ps1`; full log:
`portable_sim_verify.log`.  It builds a fake bundle at
`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\portable-sim\first\bundle` (stub `python.exe`, stub Sage tree,
stub editable loader/install plan carrying the real absolute paths), stages it,
then copies the whole bundle to
`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\portable-sim\second\deeper\bundle` and repeats the checks.

Key results (all assertions PASS, final line `RESULT: PASS`):

* stage: exit 0; `env_sage_dev.portable.bat` + 2 hooks + launcher installed;
  editable loader patched to `<bundle>\sage-10.10\build\cp312`; meson install
  plan `2 path(s) rewritten` (stub had 2 paths; the real plan has 4332);
* launcher dry run on the fake bundle: all roots resolve inside the bundle
  (`root = …\first\bundle`, sage, env, winports, data), command is
  `"…\env\sage-dev\python.exe" -m sage.cli …`, no `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn` or `D:\Users\liyi`
  path appears;
* portable activation: `CONDA_PREFIX`, `SAGE_PORTABLE_*`, `SINGULAR_BIN`,
  `SINGULARPATH`, `POLYTOPE_DATA_DIR`, `GAP_PREFIX`, `MAXIMA_FAS` and
  `SAGE_DOC_SRC` all point inside the bundle; forward-slash Maxima path
  preserved as `…/winports/maxima_loader.lisp`;
* after moving the bundle to `second\deeper\bundle`, the launcher resolves the
  new path and no longer uses the old one;
* `setup_portable.py verify` → `RESULT: PASS` on the relocated bundle; with a
  `layout.local.txt` planted inside the bundle it correctly returns FAIL;
* real development machine (unchanged tree): `portable_sage.bat --portable-info`
  → exit 0, all checks OK; `portable_sage.bat --version` → exit 0 and prints
  `10.10`.

## 10. Limitations and caveats

1. **Console scripts are not relocatable.**  34 of the 108 `Scripts\*.exe`
   launchers embed the absolute interpreter path (pip/distlib format).  The
   `sage` command itself is affected after a move; use `portable_sage.bat` (or
   `python -m sage.cli`).  Other console tools (cmake, ctest, sphinx-build, …)
   may fail in the bundle; reinstall the affected pip package in the bundle if
   you need them.
2. **`conda activate` on the relocated env is not the supported entry point.**
   The standard conda hooks are `CONDA_PREFIX`-relative and work; the custom
   hooks have a default-layout fallback (`CONDA_PREFIX%\..\..`) but a non-default
   layout or a moved env alone breaks them.  Always use `portable_sage.bat`.
3. **No rebuilding after relocation.**  `build.ninja`, `meson-private\`,
   `compile_commands.json` still contain the source paths.  The meson-python
   loader detects `build\cp312\meson-info\sage-skip-rebuild` and only serves the
   (patched) install plan; a real `meson compile` in a moved bundle is not
   supported.
4. **MSVC is optional at run time.**  `env_sage_dev.portable.bat` auto-detects
   `vcvars64.bat` (vswhere + standard 2019/2022 paths); set `SAGE_PORT_VCVARS`
   to override, or ignore it unless you compile Cython/extensions.
5. **Path length.**  Keep the bundle root short; MSVC distutils temp files and
   some tool chains still hit `MAX_PATH`.  The portable hooks set
   `TMP`/`TEMP` to `<bundle>\tmp`.
6. **Data is external** (section 7).  The bundle is ≈23 GB without it.
7. **Windows-only, win-64.**  The port targets native Windows with MSVC-built
   native libraries; `robocopy` must be used (it preserves attributes better
   than Explorer drag&drop for the conda env).
8. **Copy the env while no process uses it.**  Stop Sage/python/conda processes
   before `robocopy`; otherwise `.pyd`/`.dll` files may be locked or copied
   inconsistently.
9. **Sizes are snapshots.**  The env is still being extended by other T-tasks
   (pip packages added during T80); re-run `inspect` / `manifest` after copying
   to get current numbers.
10. **No installer.**  Inno Setup/WiX remains future work
    (see PACKAGING_ASSESSMENT.md).

## 11. Troubleshooting

* `[portable] ERROR: could not resolve a usable conda environment` → run
  `portable_sage.bat --portable-info` and check the `env root` line; set
  `SAGE_PORT_ENV_ROOT` or fix `layout.txt`.
* Sage crashes silently or prints GAP "Syntax warning" → the warning is a known
  GAP 4.16 message on this port and is harmless; for real failures run
  `SAGE_PORT_VERBOSE=1 portable_sage.bat -c "1"` and inspect the activation
  output.  Note: capturing Sage stdout through a pipe can crash the bundled
  Python build on this port; redirect to a file instead
  (`portable_sage.bat --version > out.txt 2>&1`).
* `verify` reports `STALE` for the install plan → re-run `stage` (the plan is
  patched by stage; a manually copied bundle without `stage` keeps the source
  paths).
* Import errors mentioning `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10` → `stage` was not run or the
  editable loader was not patched; re-run `stage` and check
  `stage_report.json`.
* Polytope data errors → section 7.

## 12. Verification commands for a future release

```bat
set "BUNDLE=D:\sage-bundle"
"%BUNDLE%\env\sage-dev\python.exe" "%BUNDLE%\singular-port\portable\setup_portable.py" verify --bundle-root "%BUNDLE%"
"%BUNDLE%\singular-port\portable_sage.bat" --portable-info
"%BUNDLE%\singular-port\portable_sage.bat" --version > "%TEMP%\portable_version.txt" 2>&1
type "%TEMP%\portable_version.txt"
"%BUNDLE%\singular-port\portable_sage.bat" -c "print(2+2)" > "%TEMP%\portable_smoke.txt" 2>&1
type "%TEMP%\portable_smoke.txt"
```
