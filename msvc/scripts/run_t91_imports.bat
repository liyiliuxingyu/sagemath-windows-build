@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "E=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap\element.cp312-win_amd64.pyd"
link /dump /imports "%E%" > D:\sn\singular-port\t91_element_imports.txt 2>&1
echo LINK_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_element_imports.txt
type D:\sn\singular-port\t91_element_imports.txt | findstr /i "DLL Name"
