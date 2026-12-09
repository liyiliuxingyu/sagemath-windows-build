@echo off
set ROOT=D:\sn\portable-test
if exist %ROOT% rmdir /s /q %ROOT%
mkdir %ROOT%
mkdir %ROOT%\singular-port
mklink /J %ROOT%\sage-10.10 D:\sn\sage-10.10 >nul
mklink /J %ROOT%\native D:\Users\liyi\Documents\deepseek-harness\sagemath\native >nul
mklink /J %ROOT%\winports D:\sn\winports >nul
xcopy /E /I /Y D:\sn\singular-port\portable %ROOT%\singular-port\portable >nul
copy /Y D:\sn\singular-port\portable\generated\env_sage_dev.portable.bat %ROOT%\singular-port\env_sage_dev.portable.bat >nul
copy /Y D:\sn\singular-port\portable_sage.bat %ROOT%\singular-port\portable_sage.bat >nul
copy /Y D:\sn\singular-port\env_sage_dev.bat %ROOT%\singular-port\env_sage_dev.bat >nul 2>nul
echo === ROOT tree ===
dir /b %ROOT%
echo === INFO ===
call %ROOT%\singular-port\portable_sage.bat --portable-info
echo === DRY RUN ===
set SAGE_PORT_DRY_RUN=1
call %ROOT%\singular-port\portable_sage.bat --version
set SAGE_PORT_DRY_RUN=
