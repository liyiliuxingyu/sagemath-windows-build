@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m pip install -i https://mirrors.aliyun.com/pypi/simple/ snappy > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy2.log 2>&1
echo PIP2=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy2.log
python -c "import snappy; print('snappy ok', getattr(snappy, '__version__', '?'))" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy2.log 2>&1
echo IMP2=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy2.log
