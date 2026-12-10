@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "PYTHONFAULTHANDLER=1"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m sage.doctest --serial src/sage/rings/function_field/place_polymod.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_place_polymod.log 2>&1
echo RCPP=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_place_polymod.log
python -m sage.doctest --serial src/sage/rings/function_field/divisor.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_divisor.log 2>&1
echo RCDIV=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_divisor.log
