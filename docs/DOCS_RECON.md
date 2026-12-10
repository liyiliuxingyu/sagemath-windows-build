# SageMath 10.10 native-Windows documentation build — RECONNAISSANCE

Date: 2026-12-04 20:40–22:05 (+08:00)
Author: agent `docs-recon` (subagent of `lead`)
Scope: determine the Sage 10.10 doc build system, audit installed doc deps, attempt one small
native Sphinx build, and record blockers. No pip installs / no env changes were made.
Temporary artifacts: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\_docsrecon_tmp\` (sdist copy, restored builder copy,
staged doc sources, partial build output). Deliverable: this file only.

---

## 0. Executive summary

* Sage 10.10 (this tree: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10`, `VERSION.txt` = 10.10, `sagemath 10.10` editable
  install, Python 3.12.13) builds its documentation **through Meson + Sphinx**, not through
  `sage -docbuild`. There is **no `sage_docbuild` module installed**, and `sage -docbuild` does
  not exist (the pip-installed `sage` CLI has no `--docbuild`; the developer manual explicitly says
  to use Meson targets instead).
* The doc toolchain is implemented by the separate Python distribution **`sage-docbuild`**
  (source: `src/sage_docbuild`, spkg metadata: `build/pkgs/sage_docbuild`, pip package:
  `pkgs/sage-docbuild`). The doc build driver is `src/build-docs.py` →
  `sage_docbuild.__main__:main`.
* **All Python doc dependencies are already installed and satisfy the project's own
  `pyproject.toml` `[dependency-groups] docs`** (Sphinx 9.1.0, furo, docutils 0.22.4,
  sphinx-copybutton, sphinx-inline-tabs, jupyter-sphinx 0.5.3, python-dateutil, IPython,
  matplotlib, sympy, networkx, scipy, …). **No `pip install` is required for HTML docs.**
* **Critical: this source tree is missing the documentation builder sources and the
  package-metadata generator**:
  - `src\sage_docbuild\` is an **empty directory** (0 files) → `import sage_docbuild` raises
    `ModuleNotFoundError`;
  - `pkgs\sage-docbuild\` is empty;
  - `build\` contains only the Meson build dir `cp312`; `build\sage_bootstrap\`, `build\pkgs\`,
    `build\bin\` etc. are missing → `tools/bootstrap-docs.py` cannot run
    (`ModuleNotFoundError: sage_bootstrap`) and `build-docs.py`'s
    `generate_doc_sources()` cannot work.
  The tree is otherwise **byte-identical to the official PyPI sdist `sagemath-10.10.tar.gz`**
  (checked md5 for `tools/bootstrap-docs.py`, `src/build-docs.py`, `src/doc/meson.build`,
  `src/doc/en/tutorial/index.rst`, `pyproject.toml`). Restoring those directories from the
  matching sdist is the fix; I verified the restored builder runs
  (`python src/build-docs.py --help` works from a temporary copy).
* Current Meson build dir `build\cp312` was configured with **`-Dbuild-docs=false`** (the Meson
  option default) → **no `doc-*` targets exist** (543 total targets, 0 doc targets in
  `build\cp312\meson-info\intro-targets.json`). Recon configuring
  `-Dbuild-docs=true` is required before `meson compile -C build\cp312 doc-html-…` can work.
* Three minimal-build attempts were made (details §4). They reached: restored builder imports →
  `import sage.all` → Sphinx invocation (output dir `docout/html/en/tutorial` was created), but
  never produced Sphinx output within the 10-min-scale windows, because (a) the meson-python
  **editable loader auto-triggers a full `meson compile -j1`** on Sage imports (observed process
  chain `python build-docs.py → meson.exe → meson-script.py compile --ninja-args=['-j1']`), and
  (b) `import sage.all` alone costs **~89 s CPU when idle / >4 min under load**, and the box has
  only 4 GB RAM (~0.4–0.5 GB free) while the parent agent runs builds/tests. **No Sphinx error
  was ever observed** — the blockers are environmental/infrastructural, not Sphinx correctness.
* Symlinks work in this environment (tested `os.symlink` OK), so the doc builder's
  `_static`/multidocs symlink logic is *not* a blocker here. Missing: MathJax files, graphviz
  `dot`, LaTeX/`make` (PDF only), and an unverified jupyter-sphinx 0.5.3 ↔ Sphinx 9.1 pairing.

---

## 1. Doc build system in Sage 10.10 (exact facts)

### 1.1 Entry points and layout
| Item | Path / fact |
|---|---|
| Meson doc build description | `src\doc\meson.build` — bails out (`subdir_done()`) unless Meson option `build-docs` is true and `sphinx` is importable; defines `doc-inventory-*`, `doc-html-*`, `doc-pdf-*` custom targets plus `alias_target('doc-html', …)` / `alias_target('doc-pdf', …)` |
| Makefile wrapper | `src\doc\Makefile` — `doc-html:` runs `meson compile -C ../../build/sage-distro doc-html` (editable installs use `build\cp312`, per developer docs) |
| Driver | `src\build-docs.py` → `from sage_docbuild.__main__ import main` |
| Builder package | `sage_docbuild` (separate dist; source `src\sage_docbuild`; spkg metadata `build/pkgs/sage_docbuild`; `pkgs\sage-docbuild\pyproject.toml` declares `dependencies = ["sphinx >=9.1, <10", "sphinx-copybutton"]`) |
| Source generator | `tools\bootstrap-docs.py` — generates installation guide pages, per-package (spkg) reference pages, and CLI options page; imports `sage_bootstrap` from `<SAGE_ROOT>/build` and reads `build/pkgs/*`; invoked by `src/doc/meson.build` (`custom_target('bootstrap', …)`) and by `sage_docbuild.__main__.generate_doc_sources()` |
| Per-doc config | each manual has its own `conf.py` importing `sage_docbuild.conf`; shared config also re-exported by `src/sage/misc/sagedoc_conf.py` |
| Sphinx runner | `sage_docbuild/sphinxbuild.py:runsphinx()` calls `sphinx.cmd.build.build_main(argv)` **in-process** (comment: "We don't use subprocess here, as we don't want to re-initialize Sage for every docbuild") |
| Mandatory Sage import | `sage_docbuild/__main__.py:1178` — `import sage.all` **unconditionally before every document build** |

### 1.2 Is there a `sage -docbuild`?
No. `src/bin` contains no `sage-docbuild` script; the `sage` console script is
`sage.cli.__main__:main` (see root `pyproject.toml` `[project.scripts]`).
`src/doc/en/developer/sage_manuals.rst` (line ~324) states:
> "All Sage manuals are built through Meson targets. These targets invoke the documentation
> builder in `src/sage_docbuild` … The pip-installed `sage` command does not provide the legacy
> `--docbuild` option, so use the Meson targets instead."

(The legacy CLI module still exists in the package and `src/build-docs.py` re-uses it, but only
the Meson targets are the supported user interface.)

### 1.3 Exact commands for a native Windows doc build

Given the editable install (build dir `build\cp312`), from a shell where the conda env is active:

```bat
call D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10

:: one-time: add the doc targets to the existing Meson build dir (option default is false)
meson configure build\cp312 -Dbuild-docs=true
:: alternative: meson setup --reconfigure build\cp312 -Dbuild-docs=true

:: single small target (documented in src/doc/en/developer/sage_manuals.rst)
meson compile -C build\cp312 doc-html-other-en-tutorial
:: -> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\html\en\tutorial\index.html

:: other useful targets
meson compile -C build\cp312 doc-html-reference-combinat
meson compile -C build\cp312 doc-html-reference-reference_top
meson compile -C build\cp312 doc-html            :: all HTML manuals (very long)
:: set SAGE_DOCBUILD_OPTS=--warn-links  for nitpicky broken-link reporting

:: list configured doc targets
meson introspect build\cp312 --targets | findstr doc-
```

**Direct driver invocation** (bypasses Meson, useful for one-off/minimal tests; requires
`sage_docbuild` importable and a *staged* doc source tree, because Meson normally copies every
`.rst` into `build/cp312/src/doc` and runs the bootstrap generator there):

```bat
set PYTHONPATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src        :: after restoring src\sage_docbuild
set MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312   :: suppress editable auto-rebuild (see §7)
set SAGE_NUM_THREADS=1
python src\build-docs.py en/tutorial html -o D:\tmp\docout ^
       --source D:\tmp\docsrc --no-prune-empty-dirs
:: -> D:\tmp\docout\html\en\tutorial\index.html
:: -> D:\tmp\docout\doctrees\en\tutorial\...
```

Notes:
* `--source` must point at a tree containing `en/tutorial`, plus `common/static`,
  `common/templates-furo`, `common/themes`, `common/_vendor/*.inv` (copy all of
  `src\doc` to a scratch dir; that is what Meson's `fs.copyfile` targets do).
* Do **not** pass `--use-cdns` unless you want the MathJax CDN; locally `MATHJAX_DIR` is missing
  (`<env>\share\mathjax` does not exist), so HTML pages will reference a non-existent local
  `tex-chtml.js`. `--use-cdns` (or `SAGE_USE_CDNS=yes`) avoids that.
* The Meson route **does not allow a cheap single-doc build**: `doc-html-other-en-tutorial`
  depends on `doc_bootstrap` + `reference_inventory` (inventories of all 81 reference
  sub-manuals) + `other_documents_inventory` (developer, installation). So even the tutorial
  target first builds ~83 inventory Sphinx runs that import most of the Sage library. Use the
  direct driver invocation for a *minimal* smoke test.

---

## 2. Installed versions vs. Sage 10.10 requirements

Requirement source: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\pyproject.toml`
(`dependencies` include `sphinx >=9.1, <10`; `[dependency-groups] docs = ["docutils", "furo",
"jupyter-sphinx", "python-dateutil", "sphinx >=9.1, <10", "sphinx-copybutton",
"sphinx-inline-tabs"]`). The separate `sage-docbuild` dist requires `sphinx >=9.1, <10` and
`sphinx-copybutton`.

| Package | Installed | Required / notes |
|---|---|---|
| Sphinx | **9.1.0** | `>=9.1, <10` ✓ |
| docutils | **0.22.4** | unpinned ✓ |
| furo | **2025.12.19** | ✓ |
| sphinx-copybutton | **0.5.2** | ✓ |
| sphinx-inline-tabs | **2025.12.21.14** | ✓ |
| jupyter-sphinx | **0.5.3** | unpinned; 2022 release vs Sphinx 9.1 — compatibility **unverified** (extension is auto-enabled because `sage.features.sphinx.JupyterSphinx().is_present()` returns True) |
| jupyter_client / jupyter_core | 8.9.1 / 5.9.1 | ✓ |
| IPython | 9.16.1 (+ ipython_pygments_lexers 1.1.1) | ✓ (`IPython.sphinxext.ipython_directive` imports) |
| matplotlib | 3.11.1 | ✓ (`matplotlib.sphinxext.plot_directive`) |
| sympy / networkx / scipy / numpy | 1.14.0 / 3.6.1 / 1.18.0 / 2.5.1 | ✓ |
| python-dateutil | 2.9.0.post0 | ✓ |
| Jinja2 / babel / alabaster / Pygments | 3.1.6 / 2.18.0 / 1.0.0 / 2.20.0 | ✓ |
| sphinxcontrib-* | applehelp 2.0.0, devhelp 2.0.0, htmlhelp 2.1.0, jsmath 1.0.1, qthelp 2.0.0, serializinghtml 2.0.0 | ✓ |
| sphinx_basic_ng | 1.0.0b2 | (furo dependency) ✓ |
| Sage | sagemath 10.10 editable @ D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10; `sage.version.version == 10.10` | ✓ |
| **sage-docbuild** | **not installed** | separate dist, source missing from tree (blocker #1) |
| MathJax | **missing** (`sage.env.MATHJAX_DIR` = `<env>\share\mathjax`, does not exist) | cosmetic / use `--use-cdns` |
| graphviz `dot` | not in PATH | not used by the configured extension list (no `sphinx.ext.graphviz`); only relevant if diagrams are added later |
| LaTeX / latexmk / `make` | not in PATH | PDF build impossible; `sage_docbuild.builders.DocBuilder.pdf()` literally runs `make all-pdf` |

Conclusion: **no pure-Python doc dependency needs to be installed** for HTML; do not touch the
existing versions (Sphinx 9.1.0 must stay).

---

## 3. Source-tree integrity (the most important finding)

The tree is exactly the PyPI sdist `sagemath-10.10` (downloaded to verify; 31.6 MB), with these
directories stripped/emptied after extraction:

| Missing / empty | Expected content (from matching PyPI sdist) |
|---|---|
| `src\sage_docbuild\` — empty dir (0 files) | `__init__.py`, `__main__.py` (49 KB), `builders.py` (107 KB), `conf.py` (30 KB), `sphinxbuild.py` (32 KB), `utils.py`, `build_options.py`, `ext\` (inventory_builder, multidocs, crossrefs, livedoc, members, sage_autodoc 157 KB), `vendor.py`, tests — ~570 KB total |
| `pkgs\sage-docbuild\` — empty dir | `pyproject.toml`, `MANIFEST.in`, `README.rst`, `requirements.txt`, `setup.py`, `VERSION.txt`, `tox.ini` (its package source normally comes from `src\sage_docbuild`) |
| `build\sage_bootstrap\` | `build/sage_bootstrap/*` (needed by `tools/bootstrap-docs.py`) |
| `build\pkgs\` | ~400 package-metadata dirs incl. `build/pkgs/sage_docbuild/` (`spkg-install.in`, `package-version.txt`, `dependencies`, `type`, `version_requirements.txt`) — needed for generated installation/spkg docs |
| `build\bin\`, `build\make\`, `build\platform\`, `build\setup.py`, `build\tox.ini`, `build\README.txt`, `build\.gitignore` | top-level Makefile/distro machinery (not needed for Meson-only doc builds, but part of the normal tree) |

Evidence:
* `dir /a src\sage_docbuild` → 0 files; `python -c "import sage_docbuild"` →
  `ModuleNotFoundError: No module named 'sage_docbuild'`.
* `python tools\bootstrap-docs.py --help` →
  `ModuleNotFoundError: No module named 'sage_bootstrap'`.
* After extracting the PyPI sdist, md5 comparison of 5 representative files was identical
  (`tools/bootstrap-docs.py`, `src/build-docs.py`, `src/doc/meson.build`,
  `src/doc/en/tutorial/index.rst`, `pyproject.toml`), so the sdist is the exact same revision.
* Empty-dir timestamps are 2026-11-30 10:23 while the rest of the tree is 2026-09-29 — the
  dirs were emptied during port setup (docs were never built).

### 3.1 Fix (recommended, verified to make the driver importable)

```bat
:: download once (if not already present)
python -c "import urllib.request; urllib.request.urlretrieve('https://files.pythonhosted.org/packages/27/87/3070329e0d811ce962d14971235863daf8493abe96c98fb443bd07f9bea2/sagemath-10.10.tar.gz', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sagemath-10.10.tar.gz')"
:: extract
python -m tarfile -e D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sagemath-10.10.tar.gz D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sdist-restore
:: restore the missing sources
xcopy /E /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sdist-restore\sagemath-10.10\src\sage_docbuild   D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\
xcopy /E /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sdist-restore\sagemath-10.10\build\sage_bootstrap D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\sage_bootstrap\
xcopy /E /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sdist-restore\sagemath-10.10\build\pkgs          D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\pkgs\
xcopy /E /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sdist-restore\sagemath-10.10\pkgs\sage-docbuild  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\pkgs\sage-docbuild\
```

Then either (a) put `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src` on `PYTHONPATH` for direct builds, or (b) install the
builder distribution with pip, without deps and without build isolation. (a) is the least
invasive and was validated: with a copy of the restored package on `PYTHONPATH`,
`python src/build-docs.py --help` printed the full `sage --docbuild` help and
`get_all_documents()` returned 81 reference + 31 other documents. If (b) is preferred, the
cleanest source of the package is the restored `src\sage_docbuild` (materialize
`pkgs/sage-docbuild/pyproject.toml` plus a `src` symlink to it), then
`pip install --no-deps --no-build-isolation -e pkgs\sage-docbuild`.
**Do not** `pip install sage-docbuild` from PyPI: latest on PyPI is **10.7**, this tree is 10.10
(API mismatch risk with the 10.10 `conf.py`/meson integration).

Why restoring `build\sage_bootstrap` + `build\pkgs` matters even for tutorial-only builds:
`sage_docbuild.__main__.main()` always calls `generate_doc_sources(source_dir)` before building;
`sage_root_for()` finds `tools/bootstrap-docs.py` by walking up from `build/cp312/src/doc`
(the Meson source tree), then runs the generator, which needs `sage_bootstrap` and the
`build/pkgs` metadata. Without them the Meson doc targets cannot work at all, and full
`doc-html` is impossible (installation guide, per-spkg reference pages and CLI options page are
generated).

---

## 4. Minimal build attempt — what was tried and observed

All attempts used a temporary source tree (copy of `src\doc`, 968 files / 12.2 MB) and temporary
output dir. Conda env activated, `SAGE_NUM_THREADS=1`, `PYTHONPATH=<restored sage_docbuild copy>`.

**Attempt A** (21:12): plain command (no skip marker). Process imported a Sage module and the
**meson-python editable loader started a full build**:
observed chain `python build-docs.py → meson.exe compile --ninja-args=['-j1'] →
meson-script.py compile …`; after ~6 min it was still compiling the whole project. Killed
deliberately to avoid competing with the parent agent's compiler work.
Root cause: the environment's editable install (`site-packages/_sagemath_editable_loader.py`,
a locally patched copy of the meson-python loader) **auto-rebuilds the project on import by
running `meson compile --ninja-args=['-j1']`** whenever the install plan may be stale.

**Attempt B** (21:16) with `MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312`: no rebuild
child appeared; process stayed in startup: CPU grew 0→245 s over 13 min, working set ~190 MB,
log (unbuffered) only contained `START`. Killed: 4 GB machine, ~0.4–0.5 GB free, parent agent's
tests running; `import sage.all` under load was >4 min and climbing.

**Attempt C** (21:38) with the same skip marker: this time it **got past `import sage.all`** and
created `docout/html/en/tutorial` (i.e. the Sphinx invocation was set up), but at 21:43 a
`meson.exe compile` child appeared again — the loader's `_path_hook()` rebuild path does **not**
honour `MESONPY_EDITABLE_SKIP` (only `find_spec()` does; see loader lines 302–319 vs 361–370).
Killed again. No Sphinx status lines/errors were captured before the kill (Sphinx was still in
conf/extension setup; the real logger output never reached the log).

Supporting measurements (same env):
* `import sage.all` = **88.7 s CPU** (idle machine, fresh process; 1824 public names);
  `import sage_docbuild.conf` = 78.7 s CPU (imports `sage.version`, `sage.env`, IPython lexers,
  `sage.features.sphinx`, `sage.misc.latex_macros`, `sage.misc.sagedoc`, …).
* `sphinx-build --version` → 9.1.0; `sphinx.ext.doctest`, `sage.features.sphinx.JupyterSphinx`
  (present=True), `IPython.sphinxext.ipython_directive`, `matplotlib.sphinxext.plot_directive`,
  `jupyter_sphinx`, `sphinx_copybutton`, `sphinx_inline_tabs` all import successfully.
* `sage --help` (CLI) itself did not finish within 90 s and was killed — CLI startup is very slow
  on this port too.
* **No Sphinx/Python error was captured.** The failures are environmental (missing builder
  sources + editable-loader auto-build + import cost + RAM), not Sphinx errors.

Artifacts left for inspection: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\_docsrecon_tmp\` —
`sagemath-10.10.tar.gz` (31.6 MB), `sdist\` (extracted upstream tree), `pylib\` (restored
`sage_docbuild`+`sage_bootstrap` used via PYTHONPATH), `docsrc\` (staged src/doc),
`docout\` (partial output dirs `html/en/tutorial`, empty), logs.

---

## 5. Estimated full-build time

* Full HTML = **112 document builds** (81 reference sub-manuals harvested from
  `src/doc/en/reference/*` + 31 other documents: 13 languages × tutorials/tours + en developer,
  installation, constructions, thematic_tutorials, faq, prep, website).
* Each `build-docs.py` invocation has a fixed ~1.5 min `import sage.all` overhead when the box is
  idle (measured 88.7 s), and took >4 min under load. Reference builds additionally run
  autodoc over the library, and the reference manual is built in two passes
  (inventory → html), with inventories also required by *other* documents.
* Rough estimate: **≥3 h of pure Python startup for 112 builds** (idle) up to 8–10 h under the
  current load, plus Sphinx/autodoc content work (Sage full HTML docs are ~1–2 h on Linux with
  parallelism; here builds are effectively sequential, `SAGE_NUM_THREADS=1`, single 4 GB box) —
  **realistic total 10–20 h**, and the Meson route additionally builds ~83 inventories *before*
  the first HTML target. Recommend budgeting 1–2 days and building selected manuals first.
* PDF: out of scope / impossible (no LaTeX, `make`, latexmk, xindy, fonts).

---

## 6. Windows-specific issues observed

1. **Editable auto-rebuild (biggest operational hazard).** Every Sage import may run
   `meson compile -j1` through `_sagemath_editable_loader.py`; during a porting session this
   silently kicks off a full project build and/or waits on the parent's builds. Mitigations:
   set `MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312` (guards `find_spec()`), create
   the sentinel file `build\cp312\meson-info\sage-skip-rebuild` (same guard; currently absent),
   and be aware that the loader's `_path_hook()` still calls `_rebuild()` unconditionally — for
   heavy doc work, patch that function or run docs only when the tree is quiescent.
2. **No fork / multiprocessing.** `sage_docbuild/utils.py` tries `multiprocessing.get_context('fork')`
   and falls back to the default (spawn) on Windows; the worker is a local function and is not
   picklable under spawn. Keep `SAGE_NUM_THREADS=1` (default is 1); parallel doc builds are not
   supported on Windows by this code.
3. **Symlinks are fine here** (tested `os.symlink` OK — Developer Mode/privilege present), so
   `multidocs` `_static` symlinks and `ReferenceTopBuilder`'s `_static` symlink should work.
   On a locked-down machine they would raise `OSError` (the single-file builder catches and warns;
   the multidocs/reference paths do not).
4. **PDF impossible**: `DocBuilder.pdf()` runs `make all-pdf` in the LaTeX dir; no `make`/LaTeX.
5. **MathJax**: `MATHJAX_DIR = <env>\share\mathjax` is missing; default HTML points at a missing
   local `tex-chtml.js`. Use `--use-cdns`/`SAGE_USE_CDNS=yes` (requires internet at page-render
   time) or install a mathjax tree.
6. **graphviz `dot` missing** (not currently referenced by conf.py's extension list, but
   `sphinx.ext.graphviz`/inheritance diagrams would need it if added).
7. **Console encoding**: Chinese-locale console shows mojibake for build logs; Sphinx writes
   UTF-8 HTML, so file content is fine (conf.py opens files with `encoding='utf-8'`). Batch
   redirection quirks aside, no encoding blocker seen.
8. **Path length**: staged sources live under `build\cp312\src\doc\...` (short root, OK), but
   deep `en/reference/<sub>/sage/...` doctree paths could approach MAX_PATH on an untuned
   Windows 10; enable LongPathsEnabled or keep the source root short.
9. **Resource limits**: 4 GB RAM; observed free 0.4–0.5 GB. Sphinx + sage.all + parent builds can
   page heavily; build one manual at a time.

---

## 7. TOP 5 concrete blockers to a complete docs build

1. **`src/sage_docbuild` (the documentation builder package) is missing from the tree**
   (`src\sage_docbuild` empty, `pkgs\sage-docbuild` empty, not pip-installed). Nothing can build
   docs until it is restored. Fix: restore exact 10.10 sources from the PyPI sdist (verified
   byte-identical revision) or put them on `PYTHONPATH`; do **not** pip-install the PyPI
   `sage-docbuild` 10.7.
2. **`build/sage_bootstrap` and `build/pkgs` package metadata are missing.** They are required by
   `tools/bootstrap-docs.py` and by `generate_doc_sources()`, which `sage_docbuild.__main__.main()`
   invokes for every build. Without them even `doc-html-other-en-tutorial` (Meson) fails at the
   bootstrap stage, the installation guide and per-spkg reference pages cannot be generated, and
   full `doc-html` is impossible. Restore both from the sdist.
3. **The existing Meson build dir was configured with `-Dbuild-docs=false`** (default) so **no
   `doc-*` targets exist** (`intro-targets.json`: 543 targets, 0 doc). Must run
   `meson configure build\cp312 -Dbuild-docs=true` (or `meson setup --reconfigure ...`), then the
   doc targets appear; safe but triggers a Meson regenerate and the doc targets are then very
   expensive (see #5).
4. **meson-python editable auto-rebuild races the docs build**: any Sage import can start
   `meson compile -j1` (observed), colliding with the porting builds and stalling the doc build;
   `MESONPY_EDITABLE_SKIP` only covers `find_spec()`, not `_path_hook()`. Need the sentinel
   `build\cp312\meson-info\sage-skip-rebuild`, and/or patch the loader, and/or build docs only
   when the tree is quiet.
5. **Runtime scale / resource ceiling on this machine.** Mandatory `import sage.all` (~89 s idle,
   >4 min loaded) × 112 documents + ~83 reference inventories on a 4 GB single box ⇒ ~10–20 h
   for full HTML; Meson's per-target dependency graph forces the inventory phase first. Secondary
   issues: missing MathJax (use `--use-cdns`), unverified jupyter-sphinx 0.5.3 ↔ Sphinx 9.1,
   PDF impossible (no LaTeX/make).

---

## 8. Suggested next steps (in order)

1. Restore the four missing directories from the PyPI sdist (§3.1); confirm:
   `python -c "import sage_docbuild; print(sage_docbuild.__file__)"` (with `PYTHONPATH=src`) and
   `python tools\bootstrap-docs.py --help` (with `build\sage_bootstrap` + `build\pkgs` restored).
2. Create sentinel `build\cp312\meson-info\sage-skip-rebuild` (empty file) and export
   `MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312` during doc work.
3. Reconfigure Meson (`meson configure build\cp312 -Dbuild-docs=true`) when no build is running;
   verify with `meson introspect build\cp312 --targets | findstr doc-`.
4. First smoke test with the **direct driver** on the tutorial (below), since the Meson
   `doc-html-other-en-tutorial` target drags in all reference inventories:
   ```
   set PYTHONPATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src
   set MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312
   set SAGE_NUM_THREADS=1
   python src\build-docs.py en/tutorial html -o D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\docout --source D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\docsrc --no-prune-empty-dirs --use-cdns
   ```
   (stage `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\docsrc` as a copy of `src\doc`; expect several minutes dominated by
   `import sage.all`; output `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\docout\html\en\tutorial\index.html`).
5. Then stress-test one reference sub-manual, e.g.
   `python src\build-docs.py reference/combinat html ...` (or Meson
   `doc-html-reference-combinat` after `reference` inventories exist), which exercises
   `sage_autodoc` over the native-Windows Sage library and is the most likely place to surface
   real porting bugs (imported modules, Cython docstrings, Cython autodoc).
6. Only then attempt `doc-html`; run it in a background job with a long timeout, one target at a
   time, and check `build\cp312\src\doc\html\` incrementally.
