@echo off
call "D:\sn\singular-port\build_omalloc.bat" > "D:\sn\singular-port\omalloc_rebuild2.log" 2>&1
copy /Y "D:\sn\singular-port\omalloc\omalloc.lib" "D:\sn\singular-port\install\lib\omalloc.lib" >nul
echo DONE=%ERRORLEVEL%
