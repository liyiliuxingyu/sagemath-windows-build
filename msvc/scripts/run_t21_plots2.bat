@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
set "SAGE_DOCS_PLOTS=1"
set "SAGE_NUM_THREADS=1"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\build_docs_batch.py html en/thematic_tutorials > D:\sn\singular-port\docs_build\t21_thematic_plots.log 2>&1
echo T21_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\docs_build\t21_thematic_plots.log
