@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
echo ==== help ====
sage --help | findstr /C:"Compatibility commands" /C:"--docbuild" /C:"-t, --test" /C:"-sh" /C:"-pip"
echo HELP_EXIT=%ERRORLEVEL%
echo ==== pip ====
sage -pip --version
echo PIP_EXIT=%ERRORLEVEL%
echo ==== package list (first 5) ====
sage --package list | more +0 | findstr /N /R "^" | findstr /B /R "[1-5]:"
echo PKG_EXIT=%ERRORLEVEL%
echo ==== install message ====
sage -i nonexistent
echo INSTALL_EXIT=%ERRORLEVEL%
echo ==== upgrade message ====
sage --upgrade
echo UPGRADE_EXIT=%ERRORLEVEL%
echo ==== sh ====
sage -sh echo hello-from-sage-sh
echo SH_EXIT=%ERRORLEVEL%
echo ==== docbuild help ====
sage --docbuild --help | findstr /C:"document" /C:"--docbuild" | more +0
echo DOCBUILD_EXIT=%ERRORLEVEL%
echo ==== done ====
