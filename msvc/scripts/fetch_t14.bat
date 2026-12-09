@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python D:\sn\singular-port\conda_fetch.py "D:\sn\winports\ffmpeg" ffmpeg > D:\sn\singular-port\fetch_ffmpeg.log 2>&1
echo FFMPEG=%ERRORLEVEL% >> D:\sn\singular-port\fetch_ffmpeg.log
python D:\sn\singular-port\conda_fetch.py "D:\sn\winports\imagemagick" imagemagick > D:\sn\singular-port\fetch_magick.log 2>&1
echo MAGICK=%ERRORLEVEL% >> D:\sn\singular-port\fetch_magick.log
python D:\sn\singular-port\conda_fetch.py "D:\sn\winports\jmol" jmol > D:\sn\singular-port\fetch_jmol.log 2>&1
echo JMOL=%ERRORLEVEL% >> D:\sn\singular-port\fetch_jmol.log
