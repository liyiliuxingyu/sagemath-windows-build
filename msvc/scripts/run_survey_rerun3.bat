@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-tmp-dot"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
if not exist "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2" mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2"
echo === src/sage/matrix/matrix2.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/matrix2.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__matrix2.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__matrix2.pyx.log"
echo === src/sage/matrix/matrix0.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/matrix0.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__matrix0.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__matrix0.pyx.log"
echo === src/sage/matrix/matrix1.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/matrix1.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__matrix1.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__matrix1.pyx.log"
echo === src/sage/matrix/args.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/args.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__args.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__args.pyx.log"
echo === src/sage/matrix/constructor.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/constructor.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__constructor.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun2\src__sage__matrix__constructor.pyx.log"