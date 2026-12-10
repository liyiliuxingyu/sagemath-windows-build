@echo off
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-installer\gap-4.16.1-x86_64.exe" /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /CURRENTUSER /DIR="D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap" /LOG="D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_install.log" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_install_stdout.log 2>&1
echo GAP_INSTALL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_install_stdout.log
