@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_libpolys.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild2.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys\libpolys.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_kernel.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel_rebuild2.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel\libkernel.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libkernel.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_singular_lib.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\singular_rebuild2.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\Singular\libSingular.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_sage_singular_mods.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\sage_singular_mods.log" 2>&1
echo PIPELINE2_DONE=%ERRORLEVEL%
