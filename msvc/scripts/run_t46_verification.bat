@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py verify --quick > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_verify_quick.log 2>&1
echo VERIFY_QUICK_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_verify_quick.log
python port.py verify --full > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_verify_full.log 2>&1
echo VERIFY_FULL_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_verify_full.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage --version > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_version.log 2>&1
echo VERSION_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_version.log
sage -c "from sage.all import *; print(ZZ(2)+2); print(SymmetricGroup(4).order()); print(libgap.eval('Size(SymmetricGroup(5))'))" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_smoke.log 2>&1
echo SMOKE_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_smoke.log
sage -t --serial src/sage/libs/gap/util.pyx src/sage/libs/gap/element.pyx src/sage/libs/gap/libgap.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_gap_dt.log 2>&1
echo GAP_DT_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_gap_dt.log
sage -t --serial src/sage/interfaces/gp.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_gp_dt.log 2>&1
echo GP_DT_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t46_gp_dt.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -m pip install --no-deps -i https://mirrors.aliyun.com/pypi/simple/ lrcalc > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t47_pip_lrcalc.log 2>&1
echo PIP_LRCALC_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t47_pip_lrcalc.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -c "from sage.features.lrcalc import Lrcalc; print('lrcalc_python present:', Lrcalc().is_present().is_present)" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t47_lrcalc_feature.log 2>&1
echo FEATURE_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t47_lrcalc_feature.log
