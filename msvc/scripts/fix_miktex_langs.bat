@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "MIKBIN=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64"
"%MIKBIN%\initexmf.EXE" --mklangs > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\miktex_mklangs.log 2>&1
echo MKLANG_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\miktex_mklangs.log
pip show 2>nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python build_docs_batch.py pdf en/tutorial > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pdf_single_test.log 2>&1
echo SINGLE_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pdf_single_test.log
