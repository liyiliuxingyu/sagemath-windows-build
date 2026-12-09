@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_rebuild_util3.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_rebuild_util3.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === noop-gil callback imports x3 ===
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print(1+1 if g else 0)" 2>nul
  call echo RC=%%ERRORLEVEL%%
)