@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
for %%F in (src/sage/misc/lazy_import_cache.py src/sage/misc/temporary_file.py src/sage/misc/sageinspect.py src/sage/misc/bindable_class.py src/sage/structure/dynamic_class.py src/sage/misc/package_dir.py src/sage/misc/nested_class.pyx src/sage/structure/sage_object.pyx src/sage/structure/coerce_actions.pyx src/sage/rings/factorint_pari.pyx src/sage/misc/edit_module.py src/sage/misc/misc_c.pyx src/sage/misc/randstate.pyx src/sage/misc/sage_ostools.pyx) do (
  python -m sage.doctest --serial %%F > "D:\sn\singular-port\t81_verify_%%~nF.log" 2>&1
  echo RC_%%~nF=%%ERRORLEVEL%% >> "D:\sn\singular-port\t81_verify_%%~nF.log"
)
cd /d D:\sn\singular-port
python make_classification.py > D:\sn\singular-port\t84_classify.log 2>&1
python regen_t18_report.py >> D:\sn\singular-port\t84_classify.log 2>&1
cmd /c run_capability2.bat > D:\sn\singular-port\t84_capability.log 2>&1
echo FINALIZE_DONE=%ERRORLEVEL% >> D:\sn\singular-port\t84_classify.log
