@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "W=D:\sn\winports\gap-msvc"
set "GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library"
set "CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\iostream.clang.obj" "%W%\src\iostream.c" > "%W%\iostream_port.log" 2>&1
echo IOSTREAM_COMPILE_RC=%ERRORLEVEL% >> "%W%\iostream_port.log"
if errorlevel 1 goto :done
call "D:\sn\singular-port\gap_link_attempt3.bat" >nul 2>&1
echo LINK_ATTEMPT_DONE >> "%W%\iostream_port.log"
if not exist "%W%\libgap.dll" goto :done
for %%d in ("D:\sn\sage-10.10\build\cp312\src\sage\libs\gap" "D:\sn\sage-10.10\build\cp312\src\sage\groups" "D:\sn\sage-10.10\build\cp312\src\sage\groups\matrix_gps" "D:\sn\sage-10.10\build\cp312\src\sage\groups\perm_gps" "D:\sn\sage-10.10\build\cp312\src\sage\groups\perm_gps\partn_ref2" "D:\sn\sage-10.10\build\cp312\src\sage\matrix" "D:\sn\sage-10.10\build\cp312\src\sage\coding\codecan" "D:\sn\sage-10.10\build\cp312\src\sage\combinat" "D:\sn\sage-10.10\build\cp312\src\sage\combinat\root_system" "D:\sn\sage-10.10\build\cp312\src\sage\geometry") do if exist %%d copy /Y "%W%\libgap.dll" %%d >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_exec.py > D:\sn\singular-port\gap_exec_test.log 2>&1
echo EXEC_TEST_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_exec_test.log
:done
