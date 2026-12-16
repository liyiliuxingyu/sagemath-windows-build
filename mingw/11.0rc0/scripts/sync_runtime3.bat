@echo off
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\dist\SageMath-11.0.rc0-win64" "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\runtime_bundle" /E /NFL /NDL /NJH /NJS /NP /XD "lib\python3.14" /XF "python*.exe" "python*.dll" "libpython*.dll" "python*.bat" /R:1 /W:1
echo ROBO_RC=%ERRORLEVEL%
