@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-tmp-dot"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
del /q "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\*.log" 2>nul
if not exist "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun" mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun"
echo === sage/matrix/matrix2.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/matrix/matrix2.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__matrix__matrix2.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__matrix__matrix2.pyx.log"
echo === sage/rings/complex_double.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/rings/complex_double.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__complex_double.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__complex_double.pyx.log"
echo === sage/rings/complex_mpc.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/rings/complex_mpc.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__complex_mpc.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__complex_mpc.pyx.log"
echo === sage/rings/complex_mpfr.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/rings/complex_mpfr.pyx" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__complex_mpfr.pyx.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__complex_mpfr.pyx.log"
echo === sage/rings/function_field/drinfeld_modules/drinfeld_module.py ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/rings/function_field/drinfeld_modules/drinfeld_module.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__function_field__drinfeld_modules__drinfeld_module.py.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__function_field__drinfeld_modules__drinfeld_module.py.log"
echo === sage/rings/function_field/drinfeld_modules/drinfeld_module_finite.py ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/rings/function_field/drinfeld_modules/drinfeld_module_finite.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__function_field__drinfeld_modules__drinfeld_module_finite.py.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__function_field__drinfeld_modules__drinfeld_module_finite.py.log"
echo === sage/rings/invariants/invariant_theory.py ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/rings/invariants/invariant_theory.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__invariants__invariant_theory.py.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__invariants__invariant_theory.py.log"
echo === sage/rings/fraction_field.py ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 "sage/rings/fraction_field.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__fraction_field.py.log" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_rerun\sage__rings__fraction_field.py.log"