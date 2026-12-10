@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
if exist "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib.bak" del "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib.bak"
if exist "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib" copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib.bak" >nul
lib /nologo /def:m4ri.def /out:"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib" /machine:x64
echo LIB=%ERRORLEVEL%
dir "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib"
