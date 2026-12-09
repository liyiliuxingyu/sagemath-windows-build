@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_polytopes_graphviz.py > D:\sn\singular-port\test_polytopes_graphviz.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_polytopes_graphviz.log
