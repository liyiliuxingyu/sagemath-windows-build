@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
for %%O in (entry list transpose echelon mul add det rank) do (
  python -X faulthandler -u D:\sn\singular-port\t71_gf2e_ops.py %%O > D:\sn\singular-port\t71_op_%%O.log 2>&1
  echo OP_%%O=%%ERRORLEVEL%% >> D:\sn\singular-port\t71_op_%%O.log
)
