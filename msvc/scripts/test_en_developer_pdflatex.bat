@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
set "SAGE_LATEX_ENGINE=pdflatex"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\build_docs_batch.py pdf en/developer > D:\sn\singular-port\test_en_developer_pdflatex.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_en_developer_pdflatex.log
