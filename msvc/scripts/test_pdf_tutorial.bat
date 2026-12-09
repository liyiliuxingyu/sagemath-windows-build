@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "SAGE_DOCBUILD_SKIP_SOURCES=1"
set "PATH=D:\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64;%PATH%"
cd /d D:\sn\singular-port
python -u build_docs_batch.py pdf en/tutorial > D:\sn\singular-port\pdf_tutorial_test.log 2>&1
echo TUT_RC=%ERRORLEVEL% >> D:\sn\singular-port\pdf_tutorial_test.log
