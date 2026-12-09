@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === util only ===
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\t91_mods.py util > D:\sn\singular-port\t91_mods_util.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_mods_util.log
echo === util then cmin5 ===
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\t91_mods.py util_cmin5 > D:\sn\singular-port\t91_mods_utilcmin5.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_mods_utilcmin5.log
echo === libgap import only ===
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\t91_mods.py libgap > D:\sn\singular-port\t91_mods_libgap.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_mods_libgap.log
type D:\sn\singular-port\t91_mods_util.log
echo ----------------
type D:\sn\singular-port\t91_mods_utilcmin5.log
echo ----------------
type D:\sn\singular-port\t91_mods_libgap.log