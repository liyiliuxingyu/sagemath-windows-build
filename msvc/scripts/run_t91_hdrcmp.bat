@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python t91_hdr_cmp.py > t91_hdr_cmp.log 2>&1
type t91_hdr_cmp.log