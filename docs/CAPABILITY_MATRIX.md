# Sage 10.10 native-Windows capability matrix

Snapshot date: 2026-12-06

Sage version: 10.10

## Feature summary (sage.features)

| metric | count |
|---|---|
| features defined | 139 |
| present | 113 |
| absent | 25 |
| probe errors | 0 |

## Present features (113)

`4ti2`, `benzene`, `bliss`, `buckygen`, `cddexec_gmp`, `conway_polynomials`, `coxeter3`, `cvxopt`, `database_cremona_ellcurve`, `database_cremona_mini_ellcurve`, `database_cubic_hecke`, `database_ellcurves`, `database_graphs`, `database_jones_numfield`, `database_knotinfo`, `dot2tex`, `dvipng`, `dvips`, `ecm`, `ffmpeg`, `fpylll`, `gap_package_design`, `gap_package_grape`, `gap_package_guava`, `gap_package_polenta`, `gap_package_polycyclic`, `gap_package_qpa`, `gap_package_quagroup`, `gfan`, `glucose`, `graph_genus`, `graphviz`, `imagemagick`, `info`, `internet`, `ipython`, `jmol`, `jupyter_sphinx`, `kenzo`, `kissat`, `latex`, `latex_package_tkz_graph`, `latte_int`, `libbraiding`, `libhomfly`, `lrcalc_python`, `lrslib`, `lualatex`, `mathics`, `matroid_database`, `mcqd`, `meataxe`, `meson_editable`, `mpmath`, `msolve`, `nauty`, `networkx`, `numpy`, `palp`, `pandoc`, `pdflatex`, `pdftocairo`, `pexpect`, `phitigra`, `pillow`, `plantri`, `polytopes_db`, `polytopes_db_4d`, `pplpy`, `primecountpy`, `pycosat`, `pycryptosat`, `pynormaliz`, `pyparsing`, `python_igraph`, `requests`, `rubiks`, `sage.combinat`, `sage.geometry.polyhedron`, `sage.graphs`, `sage.groups`, `sage.libs.flint`, `sage.libs.gap`, `sage.libs.linbox`, `sage.libs.m4ri`, `sage.libs.ntl`, `sage.libs.pari`, `sage.libs.singular`, `sage.misc.cython`, `sage.modular`, `sage.modules`, `sage.numerical.mip`, `sage.plot`, `sage.rings.complex_double`, `sage.rings.finite_rings`, `sage.rings.function_field`, `sage.rings.number_field`, `sage.rings.padics`, `sage.rings.real_mpfr`, `sage.schemes`, `sage.symbolic`, `sagemath_doc_html`, `scipy`, `singular`, `sirocco`, `sloane_database`, `snappy`, `sphinx`, `sympy`, `tdlib`, `threejs`, `topcom`, `xelatex`

## Absent features (25)

| feature | note |
|---|---|
| 32_bit |  |
| brial |  |
| cplex |  |
| csdp |  |
| flatter |  |
| fricas |  |
| gap_package_atlasrep | GAP 4.16.1 Windows build is MSYS2/Cygwin-based; libgap cannot be initialised in native Python (T02/T03 blocked) |
| gap_package_hap | GAP 4.16.1 Windows build is MSYS2/Cygwin-based; libgap cannot be initialised in native Python (T02/T03 blocked) |
| giac |  |
| gurobi |  |
| jupymake |  |
| khoca |  |
| macaulay2 |  |
| magma |  |
| maple |  |
| mathematica |  |
| matlab |  |
| octave |  |
| ptyprocess |  |
| rankwidth |  |
| regina |  |
| rpy2 |  |
| sage.libs.giac |  |
| sage_numerical_backends_coin |  |
| scilab |  |

## Optional components status

| component | status | evidence |
|---|---|---|
| ECL (libecl) | working | sage.libs.ecl imports; ecl_eval works (STATUS 55) |
| Maxima / maxima_lib | working | Maxima 5.49.0 built with ECL (181 fasls), maxima(1+1)=2, factor(x^2-1) (STATUS 69/70) |
| GAP / libgap | blocked | official Windows build depends on cygwin1.dll; GAP_Initialize hangs/crashes in native Python; artifacts backed up (STATUS 64/67) |
| ConPTY (interactive spawn) | working (opt-in) | WindowsConPTYSpawn in sage.interfaces.sagespawn, pywinpty backend (STATUS 66) |
| PDF documentation | partial | 3 manuals built; build_docs_batch inventory issues remain (STATUS 67) |

## Doctest regression snapshot

From T18_REGRESSION.md (core batch, 14 files): 4232 tests, 64 failures;
failure classes: AttributeError 19, NameError 12, ModuleNotFoundError 10,
KeyError 7, FileNotFoundError 6, ArithmeticError 3, RuntimeError 3, PariError 1,
ValueError 1, DeprecationWarning 1.

## Task board

30/34 tasks completed at snapshot time:
T01,T04,T06,T07,T08,T09,T10,T11,T12a-d,T13,T14,T15,T16,T17,T18,T20,T21,
T22,T23,T24,T25,T26,T27,T29,T30,T31,T05.
Open: T02/T03 (GAP runtime, blocked by MSYS2/Cygwin ABI), T28 (depends on T02),
T32 (this matrix - completed with this snapshot).

## How to regenerate

    call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
    cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_capability.py
    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\format_capability.py
