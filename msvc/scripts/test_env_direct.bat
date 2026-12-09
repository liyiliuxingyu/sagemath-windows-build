@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
where python
echo WHERE_EXIT=%ERRORLEVEL%
python -c "import sys, os; print(sys.version); print(os.environ.get('CONDA_PREFIX'))"
echo PY_EXIT=%ERRORLEVEL%
