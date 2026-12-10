# Native-Windows Sage 10.10 port - build & verification toolkit

This directory contains the working state of the native-Windows (MSVC) port of
SageMath 10.10.  The canonical documentation is in [STATUS.md](STATUS.md) and
[HANDOFF.md](HANDOFF.md); this file is the short reproducible entry point.

## Environment

* Activate the environment first: `D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\native\\miniforge3\\condabin\\activate.bat sage-dev`
  (activate.d hooks in that environment add graphviz, MiKTeX, GAP data,
  POLYTOPE_DATA_DIR, SAGE_DOC, MESONPY_EDITABLE_SKIP).
* Sage is built as a meson-python editable install in
  `D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\sage-10.10\\build\\cp312`.  The `MESONPY_EDITABLE_SKIP` hook
  prevents the editable finder from running `meson compile` during `import
  sage`.
* No mamba/conda package installations are used for dependencies: C/C++
  libraries are built with MSVC 2019 BuildTools, Python-only packages may be
  installed with pip, and conda packages are only downloaded and unpacked
  (conda_fetch.py).

## Common commands

    python port.py doctor            # toolchain checks (fast)
    python port.py verify --quick    # import Sage, check features
    python port.py verify --full     # full functional regression (long)
    python port.py build             # incremental rebuild (run_fullbuild.bat)
    python port.py clean             # ninja clean of build/cp312
    python port.py docs --name en/faq
    python port.py pdf --name en/faq

Equivalent .bat helpers kept for compatibility: run_fullbuild.bat,
run_final_verify.bat, build_docs_batch.py, t20_pdf_all.py.

## Rebuild recipes

* Pure Python edits: no rebuild needed (editable install).
* New Python module in a package: add it to that package's `meson.build`
  `py.install_sources(...)`, then `python port.py build` (reconfigure).
* Cython / C/C++ sources: edit, then `python port.py build`.
* New optional C library: build it with MSVC into `D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\<lib>`
  (include/ + lib/), patch the relevant meson.build with a Windows
  `declare_dependency`, copy runtime DLLs into `<env>\\Library\\bin`, then
  rebuild.

## Verification

* `python port.py verify --quick` must print the Sage version and True for
  the libhomfly / coxeter3 features.
* Feature inventory can be regenerated with `feature_inventory.py` (see
  STATUS.md for the last numbers).
* The full regression `run_final_verify.bat` checks the main absent/present
  features and smoke-tests key functionality; it is also the script used by
  T32 (capability matrix).

## Pitfalls

See HANDOFF.md section 二 for the complete list.  Frequent ones:
editable-finder rebuild loops, Windows path escaping in generated
`sage/config.py` (raw strings needed), MiKTeX font maps, pthreads-win32
headers before 4ti2 compat headers, MSVC alternative tokens (not/and/or).


### gftables post-processing

After rebuilding libSingular / reinstalling the Sage build, run:

    cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.bat

or simply use run_verify.bat, which calls it before the checks.  If the tables
are missing, GF(2^n) doctests abort with 0xC0000409 in factory/gfops.cc.

