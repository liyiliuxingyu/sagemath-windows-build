@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo === T06 ===
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_t06.py
echo T06_EXIT=%ERRORLEVEL%
echo === T07 ===
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_t07.py
echo T07_EXIT=%ERRORLEVEL%
echo === T07 sage integration ===
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_t07_sage.py
echo T07SAGE_EXIT=%ERRORLEVEL%
echo ALL_DONE
