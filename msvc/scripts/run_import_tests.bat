@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -X importtime -c "import json" > D:\sn\singular-port\imp_json.log 2>&1
python -X importtime -c "import unittest" > D:\sn\singular-port\imp_unittest.log 2>&1
python -X importtime -c "import email" > D:\sn\singular-port\imp_email.log 2>&1
echo DONE >> D:\sn\singular-port\imp_json.log
