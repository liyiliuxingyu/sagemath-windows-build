@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === survey_rerun logs so far ===
if exist "D:\sn\singular-port\survey_rerun" (Get-ChildItem "D:\sn\singular-port\survey_rerun" -Filter "*.log" -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + " " + $_.Length } ) else (echo no dir)
echo === gap.py doctest ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/interfaces/gap.py > D:\sn\singular-port\survey_gap_interface.log 2>&1
echo GAPIF=%ERRORLEVEL% >> D:\sn\singular-port\survey_gap_interface.log
type D:\sn\singular-port\survey_gap_interface.log | findstr /C:"failed" /C:"passed" /C:"GAPIF=" /C:"Failed example"