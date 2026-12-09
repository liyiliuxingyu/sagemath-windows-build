@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python -u D:\sn\singular-port\test_pywinpty2.py > D:\sn\singular-port\test_pywinpty2.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_pywinpty2.log
