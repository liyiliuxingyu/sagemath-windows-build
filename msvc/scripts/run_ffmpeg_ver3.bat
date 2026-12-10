@echo off
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg\Library\bin;%PATH%"
ffmpeg -version > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ffmpeg_ver4.log 2>&1
echo RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ffmpeg_ver4.log
