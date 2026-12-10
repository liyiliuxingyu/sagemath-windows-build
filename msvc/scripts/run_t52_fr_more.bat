@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\Library\miktex\texmfs\install\miktex\bin\x64;%PATH%"
set "SAGE_DOCBUILD_SKIP_SOURCES=1"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\latex\fr\faq
del /q *.aux *.toc *.out *.idx *.ind *.ilg *.log *.fls *.fdb_latexmk *.xdv 2>nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u build_docs_batch.py pdf fr/faq > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t52_fr_faq.log 2>&1
echo FRFAQ_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t52_fr_faq.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\latex\fr\a_tour_of_sage
del /q *.aux *.toc *.out *.idx *.ind *.ilg *.log *.fls *.fdb_latexmk *.xdv 2>nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u build_docs_batch.py pdf fr/a_tour_of_sage > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t52_fr_tour.log 2>&1
echo FRTOUR_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t52_fr_tour.log
