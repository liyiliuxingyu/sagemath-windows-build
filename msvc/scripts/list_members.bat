@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
lib /nologo /LIST dll_stage\libpolys.lib > libpolys_members.txt 2>&1
lib /nologo /LIST dll_stage\libkernel.lib > libkernel_members.txt 2>&1
echo DONE=%ERRORLEVEL%
