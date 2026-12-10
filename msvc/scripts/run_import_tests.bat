@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -X importtime -c "import json" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\imp_json.log 2>&1
python -X importtime -c "import unittest" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\imp_unittest.log 2>&1
python -X importtime -c "import email" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\imp_email.log 2>&1
echo DONE >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\imp_json.log
