@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg\Library\bin\libmp3lame.dll" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\mp3lame_deps2.log 2>&1
