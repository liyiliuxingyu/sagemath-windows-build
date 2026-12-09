@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\singular-port
echo === full CI ===
call "D:\sn\singular-port\run_ci.bat" --with-check-final > D:\sn\singular-port\t91_final_ci2.log 2>&1
echo CI_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_final_ci2.log
type D:\sn\singular-port\t91_final_ci2.log | findstr /C:"CI:" /C:"CI_RC" /C:"FAILED"
echo === portable bundle verify ===
call "D:\sn\singular-port\portable\verify_bundle.bat" > D:\sn\singular-port\t91_bundle_verify.log 2>&1
echo BUNDLE_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_bundle_verify.log
type D:\sn\singular-port\t91_bundle_verify.log | findstr /C:"RESULT" /C:"PASS" /C:"FAIL" /C:"BUNDLE_RC"