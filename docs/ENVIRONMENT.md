# Native Windows Sage 10.10 port - environment & validated state

Last updated: 2026-12-07 (goal round 3).  This page is the quick reference for
running and re-validating the port; deeper history is in STATUS.md.

## Activate (must use this, not plain conda activate)

    call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
    set PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%   REM needed for GAP doctests

`env_sage_dev.bat` runs vcvars64 (MSVC INCLUDE/LIB), sets CONDA_PREFIX for the
sage-dev env, sets PYTHONUTF8=1, and runs activate.d (SAGE_DOC, POLYTOPE_DATA_DIR,
PATH additions for graphviz/MiKTeX/etc).

## Validation commands

    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\port.py doctor
    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\port.py verify --quick
    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py      REM 30/31 pass in ~2 min
    python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_doctest_baseline.py --include src/sage/misc
    cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_verify.bat       REM all of the above

## Critical local patches (protect these when rebuilding/reinstalling)

| Area | Patch | Re-apply script |
|---|---|---|
| import speed | `_sagemath_editable_loader.py` caches the meson install plan (`_skip_rebuild_tree`); without it `import sage.all` takes ~250 s instead of ~7 s | `patch_editable_loader.py` |
| factorization | retry loop in `multi_polynomial_libsingular.pyx factor()` (24x) and new `SingularElement.factorize()` retry in `sage/interfaces/singular.py`; factory factorization is nondeterministic in this port | manual edits (see STATUS 100) |
| libSingular DLL | link with the NTL-consistent archives `libpolys_rebuild\libpolys_new.lib` + `kernel_rebuild\libkernel_new.lib`; use the full MSVC link.exe path (a Cygwin `link.exe` from GAP runtime shadows it - renamed `link.exe.bak`) | `restore_rebuilt_libs.bat` |
| GAP | `gap-msvc` libgap.dll/gap.exe; Windows `FuncExecuteProcess` in iostream.c; PATH split in files.gd; eager GAP init at libgap import | (built from source) |
| doctest | Windows fd capture in forker.py; run doctest runner with file redirection, never subprocess.PIPE (crashes 0xC0000409 when a child inherits the pipe) | manual edits |
| GP | ConPTYSpawn in sagespawn.py, `_use_conpty=True`, forward-slash temp paths, `GP_DATA_DIR=D:/sn/winports/pari-data/share/pari` (galdata) | `sage/interfaces/gp.py` |
| docs | MiKTeX `hyph-utf8` installed + `initexmf --mklangs`; `french.ldf` fallback `\providecommand\IfDocumentMetadataT[1]{}`; polyglossia fallback for `\g__xpg_unibidi_str`; PDF builds use `SAGE_DOCBUILD_SKIP_SOURCES=1` | `patch_french_ldf.py`, polyglossia edit |
| GAP packages | pure GAP packages load; dynamic modules are unsupported (no dynl.c in the GAP build, HAVE_DLOPEN undefined) | see STATUS 103 |

## Optional libraries installed outside conda

- `lrslib` (lrs/redund/lrsnash + liblrs.dll) unpacked from conda-forge win-64 into
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\lrslib`, binaries copied to `<env>\Library\bin`; feature `lrslib` = True.
- `lrcalc` (pip), `cvxopt` (pip) - features `lrcalc_python`, `cvxopt` = True.
- GAP runtime: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1` (174 packages);
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\link.exe` must stay renamed.
- PARI/GP: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-gcc` (gp.exe + GCC libpari); galdata in
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-data\share\pari\galdata`.

## Known limitations (short list)

- factory multivariate factorization over QQ is nondeterministic (mitigated by retries);
- GAP dynamic modules / compiled GAP packages unsupported;
- Japanese/Chinese documentation PDFs need pLaTeX/CJK engines not shipped by the local MiKTeX;
- external programs (magma/maple/mathematica/maxima binary/...) absent by design;
- linbox/givaro/fflas have no win-64 conda builds and were not ported (see STATUS 103).


### T60 fix: deterministic factory RNG + FLINT factorization fallback

The factory random generator is seeded from time(0) by default, which made
multivariate factorization over QQ nondeterministic (and often wrong) in this
port. Two local patches now fix this:

1. _factory_seed() (in multi_polynomial_libsingular.pyx and
   sage/interfaces/singular.py) calls the exported factoryseed(int) function of
   libSingular.dll before each factorization attempt, using a deterministic
   seed sweep (1, 2, 3, ...). Factorization is now fully deterministic: the
   same input always gives the same result, and the common cases succeed on
   the first attempt.
2. When factory still reports a multivariate QQ polynomial as irreducible,
   factor() falls back to FLINT 3.5 fmpq_mpoly_factor (_flint_factor_qq() in
   multi_polynomial_libsingular.pyx), which factors the polynomial correctly.
   This also fixes inputs for which factory has a deterministic algorithm bug
   (e.g. (x^2+y)*(y^2+x)).

Verified: target polynomial 50/50 correct and single-result deterministic;
(x^2+y)*(y^2+x), random products, 9*A*B^2 etc. all correct;
sage -t src/sage/interfaces/gap.py -> All tests passed.



### GAP dynamic module support (T62, native-Windows implementation)

GAP 4.16.1 on this port now has a Windows implementation of dynamic module
loading: gap-msvc/src/modules.c was patched so SyLoadModule uses
LoadLibraryA/GetProcAddress instead of POSIX dlopen.  libgap.dll and gap.exe
were rebuilt and the new libgap.dll copied next to every GAP-dependent pyd
(old copies kept as .bak).

Verified: LoadDynamicModule('hello_win.dll') loads a compiled test module and
its function can be called; normal GAP still works.  LoadPackage('atlasrep')
now reaches the module loader, but the official GAP Windows runtime ships
Cygwin-built package modules (.so), which LoadLibrary cannot load; a
MSVC rebuild of the orb package module crashed (0xC0000005), so compiled GAP
packages still need per-package ABI work.

### SnapPy (T65)

pip installed SnapPy 3.3.2 (with spherogram/FXrays/plink/snappy_manifolds
win_amd64 wheels); import snappy works, so the snappy feature can be used.



### Japanese / Chinese PDF manuals (T64)

- TinyTeX 1 (Windows) is installed at D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tinytex; tlmgr added
  platex, uplatex, jsclasses, collection-langjapanese, collection-langchinese,
  collection-xetex, and gnu-freefont (FreeSerif/FreeSans/FreeMono).
- latexmk_lite.py now supports pLaTeX/uLaTeX: with SAGE_LATEX_ENGINE=platex or
  uplatex it runs the engine passes and converts the DVI to PDF with dvipdfmx.
- The Windows LaTeX preamble injection in sage_docbuild/builders.py now guards
  the pdfTeX-only fontawesome map command with \ifdefined\pdfmapfile.
- Built successfully: ja/tutorial (244 KB, upLaTeX+dvipdfmx) and zh/tutorial
  (328 KB, XeLaTeX + xeCJK with gnu-freefont fonts).
- Chinese manuals need the gnu-freefont TeX Live package for the Sphinx default
  FreeSerif/FreeSans fonts; Japanese manuals need upLaTeX + jsclasses.



### Singular factory GF tables (gftables) - required post-build step

The factory GF(2^n) addition tables are not installed by the meson build; when
they are missing, GF(2^n) arithmetic aborts with a failed assertion in
factory/gfops.cc (process exit 0xC0000409).  The port therefore provides:

    install_gftables.py   (python; copies the 146 tables)
    install_gftables.bat  (wrapper; activate env first)

It copies subprojects/singular/factory/gftables into
$SAGE_LOCAL/share/singular/gftables and into
<port>/install/share/singular/gftables.  sage/libs/singular/singular.pyx calls
the exported libSingular.dll function set_gftable_dir() after siInit() with the
first existing candidate (SAGE_LOCAL/share/singular first, then the legacy
install path).  run_verify.bat now runs install_gftables.bat automatically.

### Givaro core MSVC build (T76)

Givaro 4.2.0 core now builds natively with clang-cl/MSVC: 36/36 translation
units, static givaro.lib, and a C++ acceptance test exercising Integer,
ZRing<Integer> and Modular<Integer> passes.  See
T76_GIVARO_REPORT.md (and .zh-CN.md) for components, caveats (static /MT
gmpxx, GMP_NO_CXX decimal-only stream output, LLP64 review pending) and the
revised effort estimate (Givaro core ~1h; production-grade lib 1-3 days;
FFLAS-FFPACK 3-7 days; LinBox 1-2 weeks).

