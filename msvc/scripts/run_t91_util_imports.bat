@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "U=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap\util.cp312-win_amd64.pyd"
link /dump /imports "%U%" > D:\sn\singular-port\t91_util_imports.txt 2>&1
findstr /C:"DLL Name" /C:"GAP_Initialize" /C:"GAP_Eval" D:\sn\singular-port\t91_util_imports.txt