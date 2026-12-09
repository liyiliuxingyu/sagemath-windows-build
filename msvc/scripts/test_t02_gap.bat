@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_t02_gap.py > D:\sn\singular-port\test_t02_gap.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_t02_gap.log
