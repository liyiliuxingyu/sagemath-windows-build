@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "PYTHONFAULTHANDLER=1"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -X faulthandler -c "import sage.all; print('sage.all ok'); import sage.rings.function_field.place_polymod; print('place_polymod ok')" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_import1.log 2>&1
echo I1=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_import1.log
python -X faulthandler -c "import sage.all; print('sage.all ok'); import sage.rings.function_field.divisor; print('divisor ok')" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_import2.log 2>&1
echo I2=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_import2.log
python -X faulthandler -c "import sage.all; print('sage.all ok'); import sage.rings.function_field.drinfeld_modules.drinfeld_module; print('drinfeld ok')" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_import3.log 2>&1
echo I3=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_import3.log
