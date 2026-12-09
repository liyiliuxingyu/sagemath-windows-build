@echo off
set "E=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
set "PATH=%E%;%E%\Library\mingw-w64\bin;%E%\Library\usr\bin;%E%\Library\bin;%E%\Scripts;C:\Windows\system32;C:\Windows"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot3"
cd /d D:\sn\sage-10.10
echo === minimal env import (no conda activation) ===
"%E%\python.exe" -c "import sage.libs.gap.util; print('util ok')"
echo MIN_RC=%ERRORLEVEL%
"%E%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo MIN2_RC=%ERRORLEVEL%
