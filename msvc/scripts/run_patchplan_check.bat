@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
"%CONDA_PREFIX%\python.exe" patch_install_plan_linbox.py