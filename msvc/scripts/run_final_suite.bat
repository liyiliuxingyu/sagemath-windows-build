@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_all.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_all.log" 2>&1
echo ALL_EXIT=%ERRORLEVEL%
python -u "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_matrix.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_matrix.log" 2>&1
echo MATRIX_EXIT=%ERRORLEVEL%
python -u "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_broad.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_broad.log" 2>&1
echo BROAD_EXIT=%ERRORLEVEL%
