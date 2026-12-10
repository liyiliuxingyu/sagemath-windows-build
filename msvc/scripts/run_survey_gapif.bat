@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-tmp-dot"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo === survey_rerun logs so far ===
if exist "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun" (Get-ChildItem "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun" -Filter "*.log" -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + " " + $_.Length } ) else (echo no dir)
echo === gap.py doctest ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/interfaces/gap.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_gap_interface.log 2>&1
echo GAPIF=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_gap_interface.log
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_gap_interface.log | findstr /C:"failed" /C:"passed" /C:"GAPIF=" /C:"Failed example"