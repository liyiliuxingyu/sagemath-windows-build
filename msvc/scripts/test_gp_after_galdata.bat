@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/interfaces/gp.py > D:\sn\singular-port\t46_gp_dt2.log 2>&1
echo GP_DT2_RC=%ERRORLEVEL% >> D:\sn\singular-port\t46_gp_dt2.log
python -c "from sage.features.all import all_features; print([(f.name, f.is_present().is_present) for f in all_features() if 'lrcalc' in f.name])" > D:\sn\singular-port\t47_lrcalc_feature2.log 2>&1
echo LRFEAT_RC=%ERRORLEVEL% >> D:\sn\singular-port\t47_lrcalc_feature2.log
