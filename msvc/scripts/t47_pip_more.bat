@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -m pip install --no-deps -i https://mirrors.aliyun.com/pypi/simple/ ptyprocess rubiks > D:\sn\singular-port\t47_pip2.log 2>&1
echo PIP2_RC=%ERRORLEVEL% >> D:\sn\singular-port\t47_pip2.log
python -m pip install --no-deps -i https://mirrors.aliyun.com/pypi/simple/ cvxopt > D:\sn\singular-port\t47_pip_cvxopt.log 2>&1
echo PIPCVX_RC=%ERRORLEVEL% >> D:\sn\singular-port\t47_pip_cvxopt.log
python -c "import ptyprocess, cvxopt; print('ptyprocess ok', ptyprocess.__version__); print('cvxopt ok', cvxopt.__version__ if hasattr(cvxopt,'__version__') else '?')" > D:\sn\singular-port\t47_imports.log 2>&1
echo IMP_RC=%ERRORLEVEL% >> D:\sn\singular-port\t47_imports.log
