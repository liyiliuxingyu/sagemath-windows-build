@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /headers "D:\sn\winports\gap-msvc\gap.exe" > "D:\sn\winports\gap-msvc\headers.txt" 2>&1
