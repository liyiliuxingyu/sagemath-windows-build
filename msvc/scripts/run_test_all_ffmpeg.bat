@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python -u D:\sn\singular-port\test_all_ffmpeg_dlls.py > D:\sn\singular-port\test_all_ffmpeg_dlls.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_all_ffmpeg_dlls.log
