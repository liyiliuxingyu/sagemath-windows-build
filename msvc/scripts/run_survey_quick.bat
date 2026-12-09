@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === matrix2 repro ===
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\survey_matrix2_repro.py > D:\sn\singular-port\survey_matrix2_repro.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\survey_matrix2_repro.log
echo === fraction repro ===
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\survey_fraction_repro.py > D:\sn\singular-port\survey_fraction_repro.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\survey_fraction_repro.log
echo === gap.py doctest ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/interfaces/gap.py > D:\sn\singular-port\survey_gap_interface.log 2>&1
echo GAPIF=%ERRORLEVEL% >> D:\sn\singular-port\survey_gap_interface.log