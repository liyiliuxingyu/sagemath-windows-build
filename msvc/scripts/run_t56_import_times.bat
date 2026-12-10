@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo === baseline import integer === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log
python -c "import time; t=time.time(); import sage.rings.integer; print('rings.integer:', round(time.time()-t,1))" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log 2>&1
echo === libgap === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log
python -c "import time; t=time.time(); import sage.libs.gap.libgap; print('libgap:', round(time.time()-t,1))" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log 2>&1
echo === maxima_lib === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log
python -c "import time; t=time.time(); import sage.interfaces.maxima_lib; print('maxima_lib:', round(time.time()-t,1))" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log 2>&1
echo === maxima interface === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log
python -c "import time; t=time.time(); from sage.interfaces.maxima import maxima; print('maxima:', round(time.time()-t,1))" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log 2>&1
echo === sage.all === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log
python -c "import time; t=time.time(); import sage.all; print('sage.all:', round(time.time()-t,1))" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log 2>&1
echo TIMES_DONE >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_import_times.log
