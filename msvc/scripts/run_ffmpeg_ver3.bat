@echo off
set "PATH=D:\sn\winports\ffmpeg\Library\bin;%PATH%"
ffmpeg -version > D:\sn\singular-port\ffmpeg_ver4.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\ffmpeg_ver4.log
