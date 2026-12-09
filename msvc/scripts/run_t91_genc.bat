@echo off
cd /d D:\sn\sage-10.10
findstr /N /C:"GAP_Initialize" build\cp312\src\sage\libs\gap\util.cp312-win_amd64.pyd.p\src\sage\libs\gap\util.pyx.c > D:\sn\singular-port\t91_gen_c_hits.txt 2>&1
type D:\sn\singular-port\t91_gen_c_hits.txt