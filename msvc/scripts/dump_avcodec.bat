@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /dependents "D:\sn\winports\ffmpeg\Library\bin\avcodec-63.dll" > D:\sn\singular-port\avcodec_deps.log 2>&1
