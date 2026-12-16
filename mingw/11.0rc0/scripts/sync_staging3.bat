@echo off
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\prefix" "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\dist\SageMath-11.0.rc0-win64" /E /NFL /NDL /NJH /NJS /NP /XD "var" "include" ".git" "share\gap" /XF "*.a" "*.bak" "*.orig" "*.msvcgap" "*.msvcbak" /R:1 /W:1
echo ROBO_RC=%ERRORLEVEL%
