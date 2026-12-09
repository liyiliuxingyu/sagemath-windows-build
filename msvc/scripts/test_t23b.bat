@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
echo ==== help ====
sage --help
echo HELP_EXIT=%ERRORLEVEL%
echo ==== pip ====
sage -pip --version
echo PIP_EXIT=%ERRORLEVEL%
echo ==== install ====
sage -i foo
echo INSTALL_EXIT=%ERRORLEVEL%
echo ==== upgrade ====
sage --upgrade
echo UPGRADE_EXIT=%ERRORLEVEL%
echo ==== sh ====
sage -sh echo hello-from-sage-sh
echo SH_EXIT=%ERRORLEVEL%
echo ==== package (head) ====
sage --package list | findstr /N /R "^" | findstr /B /R "[1-5]:"
echo PKG_EXIT=%ERRORLEVEL%
