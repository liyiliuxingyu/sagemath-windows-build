@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u run_docs_pdf_batch.py > run_docs_pdf_batch_driver.log 2>&1
echo DRIVER_RC=%ERRORLEVEL% >> run_docs_pdf_batch_driver.log
