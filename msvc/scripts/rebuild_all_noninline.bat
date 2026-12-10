@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_omalloc_gen.bat" >nul 2>&1
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_omalloc.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc_rebuild.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc\omalloc.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\omalloc.lib" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc\omalloc\omConfig.h" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include\omalloc\omConfig.h" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc\omalloc\omTables.h" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include\omalloc\omTables.h" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc\omalloc\omTables.inc" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include\omalloc\omTables.inc" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc\omalloc\omConfig.h" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include\omalloc\omConfig.h" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\omalloc\omalloc\omTables.h" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include\omalloc\omTables.h" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_libpolys.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys\libpolys.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_kernel.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel_rebuild.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel\libkernel.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libkernel.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_singular_lib.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\singular_rebuild.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\Singular\libSingular.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.lib" >nul
echo PIPELINE_DONE=%ERRORLEVEL%
