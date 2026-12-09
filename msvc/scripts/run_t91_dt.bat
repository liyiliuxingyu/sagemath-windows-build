@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === doctest libgap.pyx ===
"%CONDA_PREFIX%\python.exe" -m sage.doctest --timeout=300 --warn-long 120 src/sage/libs/gap/libgap.pyx > D:\sn\singular-port\t91_dt_libgap.log 2>&1
echo DT_LIBGAP_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_dt_libgap.log
echo === doctest element.pyx ===
"%CONDA_PREFIX%\python.exe" -m sage.doctest --timeout=300 --warn-long 120 src/sage/libs/gap/element.pyx > D:\sn\singular-port\t91_dt_element.log 2>&1
echo DT_ELEMENT_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_dt_element.log
echo === doctest util.pyx ===
"%CONDA_PREFIX%\python.exe" -m sage.doctest --timeout=300 --warn-long 120 src/sage/libs/gap/util.pyx > D:\sn\singular-port\t91_dt_util.log 2>&1
echo DT_UTIL_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_dt_util.log
echo === summaries ===
findstr /C:"passed" /C:"failed" /C:"DT_" D:\sn\singular-port\t91_dt_libgap.log D:\sn\singular-port\t91_dt_element.log D:\sn\singular-port\t91_dt_util.log