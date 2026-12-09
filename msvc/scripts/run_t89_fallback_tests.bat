@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/100_LoadPackage.tst" > D:\sn\singular-port\t89fb_test_100_LoadPackage.log 2>&1
echo RC_100_LoadPackage=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_100_LoadPackage.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss01.tst" > D:\sn\singular-port\t89fb_test_gauss01.log 2>&1
echo RC_gauss01=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss01.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss02.tst" > D:\sn\singular-port\t89fb_test_gauss02.log 2>&1
echo RC_gauss02=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss02.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss03.tst" > D:\sn\singular-port\t89fb_test_gauss03.log 2>&1
echo RC_gauss03=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss03.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss04.tst" > D:\sn\singular-port\t89fb_test_gauss04.log 2>&1
echo RC_gauss04=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss04.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss05.tst" > D:\sn\singular-port\t89fb_test_gauss05.log 2>&1
echo RC_gauss05=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss05.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss06.tst" > D:\sn\singular-port\t89fb_test_gauss06.log 2>&1
echo RC_gauss06=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss06.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss07.tst" > D:\sn\singular-port\t89fb_test_gauss07.log 2>&1
echo RC_gauss07=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss07.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss08.tst" > D:\sn\singular-port\t89fb_test_gauss08.log 2>&1
echo RC_gauss08=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_gauss08.log
python -X faulthandler -u D:\sn\singular-port\t89_test_runner.py "D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/sparsematrix.tst" > D:\sn\singular-port\t89fb_test_sparsematrix.log 2>&1
echo RC_sparsematrix=%ERRORLEVEL% >> D:\sn\singular-port\t89fb_test_sparsematrix.log