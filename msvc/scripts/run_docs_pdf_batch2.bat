@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u run_docs_pdf_batch2.py > run_docs_pdf_batch2_driver.log 2>&1
echo DRIVER2_RC=%ERRORLEVEL% >> run_docs_pdf_batch2_driver.log
