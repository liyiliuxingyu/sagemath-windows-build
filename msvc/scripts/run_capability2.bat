@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -c "from sage.features.all import all_features; names=['cvxopt','rubiks','lrcalc_python','ptyprocess']; print([(f.name, f.is_present().is_present) for f in all_features() if f.name in names])" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t47_feature_check3.log 2>&1
echo FC3_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t47_feature_check3.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u build_capability.py > capability_build2.log 2>&1
echo CAPB2_RC=%ERRORLEVEL% >> capability_build2.log
python format_capability.py > capability_format2.log 2>&1
echo CAPF2_RC=%ERRORLEVEL% >> capability_format2.log
