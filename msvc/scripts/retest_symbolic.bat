@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u -c "import sage.all as sage; x=sage.var('x'); print(((x+1)**3).expand(), sage.diff(x**3,x), sage.sin(x).subs(x=1).n())" > D:\sn\singular-port\t57_symbolic_retest.log 2>&1
echo SYM2_RC=%ERRORLEVEL% >> D:\sn\singular-port\t57_symbolic_retest.log
