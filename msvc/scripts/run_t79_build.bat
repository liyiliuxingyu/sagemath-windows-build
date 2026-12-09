@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "SAGE_DOCBUILD_SKIP_SOURCES=1"
set "SAGE_DOCS_PLOTS=1"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\singular-port
python -u build_docs_batch.py pdf en/a_tour_of_sage >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_a_tour_of_sage=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/constructions >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_constructions=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/developer >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_developer=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/faq >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_faq=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/installation >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_installation=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/prep >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_prep=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/tutorial >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_tutorial=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/thematic_tutorials >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_thematic_tutorials=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
python -u build_docs_batch.py pdf en/reference >> D:\sn\singular-port\t79_build.log 2>&1
echo BATCH_reference=%ERRORLEVEL% >> D:\sn\singular-port\t79_build.log
echo T79_DONE >> D:\sn\singular-port\t79_build.log