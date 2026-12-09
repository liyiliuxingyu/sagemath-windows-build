@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === sage.all + gap ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('(1,2,3)*(2,3)')); print(SymmetricGroup(5).order())"
echo ALL=%ERRORLEVEL%
echo === gap doctests ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/libs/gap/libgap.pyx src/sage/libs/gap/element.pyx src/sage/libs/gap/util.pyx > D:\sn\singular-port\t91_dt5.log 2>&1
echo DT=%ERRORLEVEL% >> D:\sn\singular-port\t91_dt5.log
type D:\sn\singular-port\t91_dt5.log | findstr /C:"failed" /C:"passed" /C:"DT=" /C:"Failed example"
echo === T89 gauss ===
call "D:\sn\singular-port\run_t89_libgap3.bat" >nul 2>&1
echo T89=%ERRORLEVEL%
echo === permgroup doctests ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\t91_dt_perm.log 2>&1
echo PERM=%ERRORLEVEL% >> D:\sn\singular-port\t91_dt_perm.log
type D:\sn\singular-port\t91_dt_perm.log | findstr /C:"failed" /C:"passed" /C:"PERM=" /C:"Failed example"