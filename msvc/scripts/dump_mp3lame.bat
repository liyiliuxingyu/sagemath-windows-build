@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /dependents "D:\sn\winports\ffmpeg\Library\bin\libmp3lame.DLL" > D:\sn\singular-port\mp3lame_deps.log 2>&1
