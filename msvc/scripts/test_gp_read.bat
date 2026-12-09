@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -c "from sage.interfaces.gp import gp; import tempfile; f=tempfile.NamedTemporaryFile(suffix='.txt',delete=False); f.write(b'x = 22;\n'); f.close(); gp.read(f.name); print('read x=', gp.get('x').strip()); print('long:', gp._eval_line('a='+str(list(range(2000))))[:30])" > D:\sn\singular-port\gp_read_test.log 2>&1
echo GPREAD_RC=%ERRORLEVEL% >> D:\sn\singular-port\gp_read_test.log
