@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -c "import sage.parallel.use_fork as m; print('FILE:', m.__file__); import inspect; print('has fallback:', 'hasattr(os, \"fork\")' in inspect.getsource(m.Fork.__call__))" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_usefork.log 2>&1
echo RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_usefork.log
