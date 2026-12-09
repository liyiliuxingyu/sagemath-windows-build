@echo off
call "D:\sn\singular-port\build_omalloc_gen.bat" >nul 2>&1
call "D:\sn\singular-port\build_omalloc.bat" > "D:\sn\singular-port\omalloc_rebuild.log" 2>&1
copy /Y "D:\sn\singular-port\omalloc\omalloc.lib" "D:\sn\singular-port\install\lib\omalloc.lib" >nul
copy /Y "D:\sn\singular-port\omalloc\omalloc\omConfig.h" "D:\sn\singular-port\include\omalloc\omConfig.h" >nul
copy /Y "D:\sn\singular-port\omalloc\omalloc\omTables.h" "D:\sn\singular-port\include\omalloc\omTables.h" >nul
copy /Y "D:\sn\singular-port\omalloc\omalloc\omTables.inc" "D:\sn\singular-port\include\omalloc\omTables.inc" >nul
copy /Y "D:\sn\singular-port\omalloc\omalloc\omConfig.h" "D:\sn\singular-port\install\include\omalloc\omConfig.h" >nul
copy /Y "D:\sn\singular-port\omalloc\omalloc\omTables.h" "D:\sn\singular-port\install\include\omalloc\omTables.h" >nul
call "D:\sn\singular-port\build_libpolys.bat" > "D:\sn\singular-port\libpolys_rebuild.log" 2>&1
copy /Y "D:\sn\singular-port\libpolys\libpolys.lib" "D:\sn\singular-port\install\lib\libpolys.lib" >nul
call "D:\sn\singular-port\build_kernel.bat" > "D:\sn\singular-port\kernel_rebuild.log" 2>&1
copy /Y "D:\sn\singular-port\kernel\libkernel.lib" "D:\sn\singular-port\install\lib\libkernel.lib" >nul
call "D:\sn\singular-port\build_singular_lib.bat" > "D:\sn\singular-port\singular_rebuild.log" 2>&1
copy /Y "D:\sn\singular-port\Singular\libSingular.lib" "D:\sn\singular-port\install\lib\libSingular.lib" >nul
echo PIPELINE_DONE=%ERRORLEVEL%
