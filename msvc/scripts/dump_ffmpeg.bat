@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /dependents "D:\sn\winports\ffmpeg\Library\bin\ffmpeg.exe" > D:\sn\singular-port\ffmpeg_deps2.log 2>&1
