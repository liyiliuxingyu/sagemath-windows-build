@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python -m pip install --no-input imageio-ffmpeg > D:\sn\singular-port\pip_ffmpeg.log 2>&1
echo PIP=%ERRORLEVEL% >> D:\sn\singular-port\pip_ffmpeg.log
Get-Content D:\sn\singular-port\pip_ffmpeg.log -Encoding UTF8 | Select-Object -Last 4
