@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
python -u -c "import time; t=time.time(); import sage.all; print('sage.all OK', round(time.time()-t,1))" > D:\sn\singular-port\test_import_sageall.log 2>&1
echo SAGEALL=%ERRORLEVEL% >> D:\sn\singular-port\test_import_sageall.log
python -u -c "import time; t=time.time(); import sage.libs.gap.element; print('element OK', round(time.time()-t,1))" > D:\sn\singular-port\test_import_gap_element.log 2>&1
echo ELEMENT=%ERRORLEVEL% >> D:\sn\singular-port\test_import_gap_element.log
