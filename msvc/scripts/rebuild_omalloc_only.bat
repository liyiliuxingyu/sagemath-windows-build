@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_omalloc.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc_rebuild2.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc\omalloc.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\omalloc.lib" >nul
echo DONE=%ERRORLEVEL%
