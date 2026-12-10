@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py doctor > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_doctor.log 2>&1
echo DOCTOR_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_doctor.log
python check_final.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_check_final.log 2>&1
echo CHECK_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_check_final.log
python -c "import jupyterlab; print('jupyterlab', jupyterlab.__version__)" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_jupyter.log 2>&1
echo JLAB_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_jupyter.log
jupyter kernelspec list >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_jupyter.log 2>&1
echo KSPEC_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_report_jupyter.log
