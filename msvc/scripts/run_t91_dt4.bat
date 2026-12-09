@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === warning check ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print(g.libgap.eval('1+1'))"
echo RC=%ERRORLEVEL%
echo === doctests ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/libs/gap/libgap.pyx src/sage/libs/gap/element.pyx src/sage/libs/gap/util.pyx > D:\sn\singular-port\t91_dt4_all.log 2>&1
echo DT_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_dt4_all.log
type D:\sn\singular-port\t91_dt4_all.log | findstr /C:"failed" /C:"passed" /C:"DT_RC" /C:"Failed example"