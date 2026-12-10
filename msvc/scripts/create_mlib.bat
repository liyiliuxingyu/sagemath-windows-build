@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\t
cl /nologo /c /MD empty_m.c > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\create_mlib.log 2>&1
lib /nologo /OUT:"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m.lib" empty_m.obj >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\create_mlib.log 2>&1
echo LIB_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\create_mlib.log
