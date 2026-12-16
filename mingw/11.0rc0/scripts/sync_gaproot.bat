@echo off
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\prefix\share\gap" "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\dist\SageMath-11.0.rc0-win64\share\gap" /MIR /NFL /NDL /NJH /NJS /NP /R:1 /W:1
echo GAPRC=%ERRORLEVEL%
