@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
echo === ctypes dll load ===
"%CONDA_PREFIX%\python.exe" -c "import ctypes; lib=ctypes.CDLL('libgap.dll'); print('dll loaded')"
echo DLL_RC=%ERRORLEVEL%
echo === cdb presence ===
if exist "C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe" (echo CDB_OK) else (echo CDB_MISSING)
