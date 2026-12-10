@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
set "LOGDIR=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctests"
if not exist "%LOGDIR%" mkdir "%LOGDIR%"
echo ==== GROUP A polyhedron ==== 
sage -t --long src/sage/geometry/polyhedron/ > "%LOGDIR%\A_polyhedron.log" 2>&1
echo A_EXIT=%ERRORLEVEL%
echo ==== GROUP B lattice/triangulation/ppl ==== 
sage -t --long src/sage/geometry/lattice_polytope.py src/sage/geometry/triangulation/ src/sage/numerical/backends/ppl_backend_test.py > "%LOGDIR%\B_lattice.log" 2>&1
echo B_EXIT=%ERRORLEVEL%
echo ==== GROUP C gfan/latte/msolve/tdlib ==== 
sage -t src/sage/interfaces/gfan.py src/sage/interfaces/latte.py src/sage/rings/polynomial/msolve.py src/sage/graphs/graph_decompositions/tdlib.pyx > "%LOGDIR%\C_features.log" 2>&1
echo C_EXIT=%ERRORLEVEL%
echo ==== GROUP D singular interface ==== 
sage -t src/sage/interfaces/singular.py > "%LOGDIR%\D_singular.log" 2>&1
echo D_EXIT=%ERRORLEVEL%
echo ALL_DONE
