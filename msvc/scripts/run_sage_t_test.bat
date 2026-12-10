@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo ==== demo ====
sage -t D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_demo.py
echo DEMO_EXIT=%ERRORLEVEL%
echo ==== real module ====
sage -t src/sage/geometry/polyhedron/ppl_lattice_polytope.py
echo REAL_EXIT=%ERRORLEVEL%
echo SAGE_T_TEST_DONE
