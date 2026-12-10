# Build/test batching strategy for the Sage 10.10 Windows port on a 4 GB machine (T30)

English translation.  Chinese original: [BATCH_STRATEGY.md](BATCH_STRATEGY.md).

Machine: 4 GB RAM, Windows 10/11 x64, no WSL/Cygwin/MSYS2/MinGW, MSVC 2019 + clang-cl.

## 1. Native build (-j1)
- Always use run_fullbuild.bat: meson compile -C build/cp312 -j 1 (it runs
  vcvars64, activates sage-dev, and points LIB/INCLUDE at conda's Library).
- After editing meson.build run meson setup --reconfigure build/cp312 +
  meson compile: reconfigure regenerates all 1666 targets (~5-8 min); script
  reconfigure.bat.
- Do not run several meson/ninja instances in parallel; on 4 GB two
  compilers can trigger swapping.

## 2. HTML documentation (doc-html / inventory)
- Use build_docs_batch.py (single-process batching; avoids 3-4 min Sage
  import per manual).
- Batch sizes: inventory 40 manuals/process (low memory); HTML 8
  manuals/process (Sphinx autodoc peaks ~1.4 GB; 8 was stable in practice).
- Options: --use-cdns (followed by automatic MathJax offline localisation),
  --no-plot, --keep-going, --no-prune-empty-dirs.
- After the build build_docs_batch.py runs localize_mathjax() automatically
  (rewrites new pages to relative html/_static/mathjax paths; disable with
  SAGE_DOCS_OFFLINE_MATHJAX=0).
- For large batches use background jobs + logs (docs_build/*.log); parse
  failures from the BATCH_FAILURES line, then rerun with
  rerun_failed_docs.py.

## 3. PDF documentation
- Toolchain: MiKTeX 24.4 portable (D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt) +
  latexmk_lite.py, SAGE_LATEX_ENGINE=pdflatex (lualatex for languages needing
  it).
- Build one manual per run: python build_docs_batch.py pdf <manual>;
  en/faq took about 9 minutes on this machine.
- Do not run PDF builds while an HTML batch is running (two Sage processes +
  Sphinx exceed memory).

## 4. doctest (sage -t)
- Windows uses the in-process serial forker only: one file/module at a time;
  directories are expanded serially.
- Memory use is below Sphinx; can run beside light tasks, but never two Sage
  doctest processes at once.
- Known GAP-related modules fail in some environments as expected, not a
  runner problem.

## 5. Data and tool locations
- graphviz: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz (PATH injected by activate.d)
- MiKTeX: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt
- pthreads-win32: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pthreads
- conda unpack root: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ (pkgs, build, perl, tex-alt...)
- 4d polytopes data (11 GB): D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes,
  pointed to by POLYTOPE_DATA_DIR in activate.d (no longer inside env\share).
- MathJax: env\share\mathjax (23 MB), copied to doc html/_static/mathjax.

## 6. Common scripts
| script | purpose |
|---|---|
| run_fullbuild.bat | incremental meson build (-j1) |
| reconfigure.bat | meson reconfigure + compile (after meson.build changes) |
| build_docs_batch.py | build manuals (html/inventory/pdf) |
| build_docs_html2.bat / finish_docs.bat | full HTML finishing |
| rerun_failed_docs.py | rerun manuals that failed in a log |
| offline_mathjax.py | full offline localisation (incremental version built into batch driver) |
| final_verify.py / run_final_verify.bat | functional regression (ALL CHECKS PASSED) |
| conda_fetch.py | download a conda-forge .conda package and unpack it (no conda env install) |
| feature_inventory.py | feature availability statistics |

## 7. Notes
- Do not install build dependencies with mamba/conda (it may change/remove
  gmp/flint/ntl/pari in the env).
- Long tasks go to background jobs; on 4 GB at most 2 heavy processes.
- Write docs/data to D:; keep the env small (externalise data to
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data).
