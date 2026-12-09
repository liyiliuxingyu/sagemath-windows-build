@echo off
call "D:\sn\singular-port\build_libpolys.bat" > "D:\sn\singular-port\libpolys_rebuild3.log" 2>&1
copy /Y "D:\sn\singular-port\libpolys\libpolys.lib" "D:\sn\singular-port\install\lib\libpolys.lib" >nul
call "D:\sn\singular-port\build_sage_singular_mods.bat" > "D:\sn\singular-port\sage_singular_mods2.log" 2>&1
echo DONE=%ERRORLEVEL%
