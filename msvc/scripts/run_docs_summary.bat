@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\docs_summary.py > D:\sn\singular-port\docs_build\summary_final.txt 2>&1
