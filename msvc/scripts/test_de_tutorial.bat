@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\build_docs_batch.py pdf de/tutorial > D:\sn\singular-port\test_de_tutorial.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_de_tutorial.log
