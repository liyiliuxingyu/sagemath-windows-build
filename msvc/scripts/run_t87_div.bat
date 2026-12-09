@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t87_div_div1.py > D:\sn\singular-port\t87_div_div1.log 2>&1
echo C=div1 %ERRORLEVEL% >> D:\sn\singular-port\t87_div_div1.log
python -X faulthandler -u D:\sn\singular-port\t87_div_div2.py > D:\sn\singular-port\t87_div_div2.log 2>&1
echo C=div2 %ERRORLEVEL% >> D:\sn\singular-port\t87_div_div2.log
python -X faulthandler -u D:\sn\singular-port\t87_div_div3.py > D:\sn\singular-port\t87_div_div3.log 2>&1
echo C=div3 %ERRORLEVEL% >> D:\sn\singular-port\t87_div_div3.log
python -X faulthandler -u D:\sn\singular-port\t87_div_div4.py > D:\sn\singular-port\t87_div_div4.log 2>&1
echo C=div4 %ERRORLEVEL% >> D:\sn\singular-port\t87_div_div4.log
python -X faulthandler -u D:\sn\singular-port\t87_div_div5.py > D:\sn\singular-port\t87_div_div5.log 2>&1
echo C=div5 %ERRORLEVEL% >> D:\sn\singular-port\t87_div_div5.log
python -X faulthandler -u D:\sn\singular-port\t87_div_div6.py > D:\sn\singular-port\t87_div_div6.log 2>&1
echo C=div6 %ERRORLEVEL% >> D:\sn\singular-port\t87_div_div6.log