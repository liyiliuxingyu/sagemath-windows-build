# Usage guide / 使用指南

English original.  Chinese translation: [USAGE.zh-CN.md](USAGE.zh-CN.md).

## 1. Activate the environment

```bat
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
set PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%    REM only needed for GAP tests/Exec
```

`env_sage_dev.bat` runs `vcvars64` (MSVC include/lib), sets CONDA_PREFIX for
the `sage-dev` env, sets PYTHONUTF8, and executes the env's activate.d
scripts (SAGE_DOC, POLYTOPE_DATA_DIR, graphviz/MiKTeX paths).  Do not use a
plain `conda activate` - `cython()`, GAP and GP need the MSVC environment.

## 2. Run Sage

```bat
sage --version
sage -c "print(factor(2024))"
sage -t --serial src/sage/interfaces/gap.py
sage --docbuild en/faq html
```

## 3. Port tooling (`port.py`)

```bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py doctor           REM toolchain sanity
python port.py verify --quick  REM import + key features
python port.py verify --full   REM run_final_verify.bat
python port.py build           REM incremental rebuild (run_fullbuild.bat)
python port.py clean           REM ninja clean of build/cp312
python port.py docs --what html --name en/faq
python port.py pdf --name en/faq
```

## 4. Verification scripts

```bat
cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_verify.bat   REM doctor + quick verify + check_final + doctest sample
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py    REM 31 functional checks, ~2-4 min
```

`check_final.py` uses per-case timeout (default 180 s) and a free-memory
guard; results are written to `check_final_results.json`.  Expected: 30/31
pass; the only fixed failure is `interfaces_maxima` (no external `maxima`
binary; `maxima_lib` is available).

## 5. Doctest baseline runner (`run_doctest_baseline.py`)

```bat
python run_doctest_baseline.py --include src/sage/misc --timeout 900 --tag batch1
python run_doctest_baseline.py --include src/sage/structure --timeout 900 --tag batch2
python run_doctest_baseline.py --include src/sage/rings --timeout 900 --tag batch3
```

- Resumable: state in `doctest_baseline_state.json`; already-recorded files
  are skipped.  `--rerun-failed` retries failed files only.
- One file per run, per-file timeout (process tree killed with
  `taskkill /F /T`), logs in `doctest_baseline_logs/`, markdown report in
  `T18_REGRESSION_auto.md`.
- **Never** capture the doctest runner through subprocess PIPE (0xC0000409);
  the driver redirects to files, which is safe.

## 6. Documentation builds

```bat
set SAGE_DOCBUILD_SKIP_SOURCES=1   REM reuse generated sources
set SAGE_DOCS_PLOTS=1              REM enable plot directives (default: --no-plot)
python build_docs_batch.py html en/faq
python build_docs_batch.py pdf fr/tutorial
```

- Output: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\{html,pdf}`.
- HTML MathJax is localised automatically (offline).  PDFs use lualatex via
  the portable MiKTeX in `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt`.
- French PDFs need `hyph-utf8` (installed) and the `french.ldf` fallback
  patch; Japanese/Chinese PDFs need pLaTeX2e/CJK engines not shipped by
  MiKTeX 24.4.

## 7. Feature inventory / capability matrix

```bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python build_capability.py        REM writes capability_matrix.json
python format_capability.py       REM writes CAPABILITY_MATRIX.md
```

Latest baseline: 139 features, 105 present, 34 absent, 0 errors.

## 8. Rebuild environment (important)

- Incremental build: `cmd /c run_fullbuild.bat` (meson, -j1).
- After changing `meson.build`: `reconfigure.bat` (full reconfigure ~5-8 min).
- After reinstalling/reconfiguring the editable hook: re-run
  `python patch_editable_loader.py` or `import sage.all` becomes ~250 s.
- libSingular rebuild: use `libpolys_rebuild\libpolys_new.lib` +
  `kernel_rebuild\libkernel_new.lib` and the **full MSVC link.exe path**
  (the GAP runtime Cygwin `link.exe` shadows it - it was renamed to
  `link.exe.bak`; do not restore it).

## 9. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `import sage.all` takes minutes | editable-loader patch missing -> run `patch_editable_loader.py` |
| link errors 0xC0000135 | wrong `link.exe` (GAP runtime) or conda activation after vcvars -> use env_sage_dev.bat + full MSVC path |
| doctest runner crashes 0xC0000409 | captured through PIPE -> redirect to a file |
| random FileNotFoundError in `~/.sage/cache` | concurrent Sage processes -> run serially |
| GAP not starting | add `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc` to PATH |
| GP/galdata errors | ensure `D:/sn/winports/pari-data/share/pari` exists (GP_DATA_DIR) |
| French PDF fails | install hyph-utf8 + `patch_french_ldf.py` |
| japanese/chinese PDF fails | pLaTeX/CJK engine not available in MiKTeX 24.4 |
| `interfaces_maxima` fails | external maxima binary absent; use `maxima_lib` |

## 10. Locations / environment variables

- SAGE_ROOT `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10`, build `build/cp312`
- PORT_DIR `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port`, native libs `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports`
- GAP runtime `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1`
- PARI/GP `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-gcc`; galdata `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-data`
- MiKTeX `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt`; graphviz `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz`
- `POLYTOPE_DATA_DIR` -> `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes`
- `MESONPY_EDITABLE_SKIP` -> `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312`


## 11. Expected failures / expected lists

- doctest_baseline_expected.json: dict of relative/path.py -> reason. The
  baseline runner marks listed files as expected when they fail and records
  the reason; the summary prints expected=N separately from fail/timeout=M.
- check_final.py: EXPECTED dict at the top (currently interfaces_maxima);
  expected checks are counted as passed with a note.
- Regenerate the markdown report after editing the state:
  python regen_t18_report.py

