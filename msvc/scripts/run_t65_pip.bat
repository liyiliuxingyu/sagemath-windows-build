@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m pip install --no-deps -i https://mirrors.aliyun.com/pypi/simple/ snappy spherogram > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy.log 2>&1
echo PIP1=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy.log
python -c "import snappy; print('snappy ok', snappy.__version__)" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy.log 2>&1
echo IMP1=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t65_pip_snappy.log
