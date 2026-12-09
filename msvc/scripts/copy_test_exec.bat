@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "W=D:\sn\winports\gap-msvc"
for %%d in ("D:\sn\sage-10.10\build\cp312\src\sage\libs\gap" "D:\sn\sage-10.10\build\cp312\src\sage\groups" "D:\sn\sage-10.10\build\cp312\src\sage\groups\matrix_gps" "D:\sn\sage-10.10\build\cp312\src\sage\groups\perm_gps" "D:\sn\sage-10.10\build\cp312\src\sage\groups\perm_gps\partn_ref2" "D:\sn\sage-10.10\build\cp312\src\sage\matrix" "D:\sn\sage-10.10\build\cp312\src\sage\coding\codecan" "D:\sn\sage-10.10\build\cp312\src\sage\combinat" "D:\sn\sage-10.10\build\cp312\src\sage\combinat\root_system" "D:\sn\sage-10.10\build\cp312\src\sage\geometry") do if exist %%d copy /Y "%W%\libgap.dll" %%d >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_exec.py > D:\sn\singular-port\gap_exec_test6.log 2>&1
echo EXEC6_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_exec_test6.log
