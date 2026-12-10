@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_libpolys.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild3.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys\libpolys.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_sage_singular_mods.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\sage_singular_mods2.log" 2>&1
echo DONE=%ERRORLEVEL%
