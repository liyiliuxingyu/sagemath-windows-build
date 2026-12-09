@echo off
"D:\sn\winports\ffmpeg\Library\bin\ffmpeg.exe" -version > D:\sn\singular-port\ffmpeg_ver2.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\ffmpeg_ver2.log
