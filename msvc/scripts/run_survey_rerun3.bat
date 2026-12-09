@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
if not exist "D:\sn\singular-port\survey_rerun2" mkdir "D:\sn\singular-port\survey_rerun2"
echo === src/sage/matrix/matrix2.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/matrix2.pyx" > "D:\sn\singular-port\survey_rerun2\src__sage__matrix__matrix2.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\sn\singular-port\survey_rerun2\src__sage__matrix__matrix2.pyx.log"
echo === src/sage/matrix/matrix0.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/matrix0.pyx" > "D:\sn\singular-port\survey_rerun2\src__sage__matrix__matrix0.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\sn\singular-port\survey_rerun2\src__sage__matrix__matrix0.pyx.log"
echo === src/sage/matrix/matrix1.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/matrix1.pyx" > "D:\sn\singular-port\survey_rerun2\src__sage__matrix__matrix1.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\sn\singular-port\survey_rerun2\src__sage__matrix__matrix1.pyx.log"
echo === src/sage/matrix/args.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/args.pyx" > "D:\sn\singular-port\survey_rerun2\src__sage__matrix__args.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\sn\singular-port\survey_rerun2\src__sage__matrix__args.pyx.log"
echo === src/sage/matrix/constructor.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "src/sage/matrix/constructor.pyx" > "D:\sn\singular-port\survey_rerun2\src__sage__matrix__constructor.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\sn\singular-port\survey_rerun2\src__sage__matrix__constructor.pyx.log"