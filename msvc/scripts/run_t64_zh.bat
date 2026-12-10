@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tinytex\TinyTeX\bin\windows;%PATH%"
set "SAGE_DOCBUILD_SKIP_SOURCES=1"
set "SAGE_LATEX_ENGINE=xelatex"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\latex\zh\tutorial
del /q *.aux *.toc *.out *.idx *.ind *.ilg *.log *.fls *.fdb_latexmk *.xdv 2>nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u build_docs_batch.py pdf zh/tutorial > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t64_zh.log 2>&1
echo ZH_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t64_zh.log
dir D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\pdf\zh\tutorial >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t64_zh.log 2>&1
