@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg\Library\bin
for %%f in (avcodec-63.dll avformat-63.dll avutil-61.dll swresample-7.dll swscale-10.dll avfilter-12.dll avdevice-63.dll) do dumpbin /nologo /dependents %%f >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ffmpeg_deps3.log 2>&1
