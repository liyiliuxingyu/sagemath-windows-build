@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
for %%O in (entry list transpose echelon mul add det rank) do (
  python -X faulthandler -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_gf2e_ops.py %%O > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_op_%%O.log 2>&1
  echo OP_%%O=%%ERRORLEVEL%% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_op_%%O.log
)
