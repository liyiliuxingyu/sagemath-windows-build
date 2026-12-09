@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === pre=none ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_smoke_pre.py  > D:\sn\singular-port\t91_smoke_none.log 2>&1
echo RC_none=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke_none.log
echo === pre=sage.structure.element ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_smoke_pre.py sage.structure.element > D:\sn\singular-port\t91_smoke_sage_structure_element.log 2>&1
echo RC_sage_structure_element=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke_sage_structure_element.log
echo === pre=sage.rings.integer ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_smoke_pre.py sage.rings.integer > D:\sn\singular-port\t91_smoke_sage_rings_integer.log 2>&1
echo RC_sage_rings_integer=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke_sage_rings_integer.log
echo === pre=sage.libs.singular.function ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_smoke_pre.py sage.libs.singular.function > D:\sn\singular-port\t91_smoke_sage_libs_singular_function.log 2>&1
echo RC_sage_libs_singular_function=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke_sage_libs_singular_function.log
echo === pre=sage.rings.polynomial.polynomial_ring ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_smoke_pre.py sage.rings.polynomial.polynomial_ring > D:\sn\singular-port\t91_smoke_sage_rings_polynomial_polynomial_ring.log 2>&1
echo RC_sage_rings_polynomial_polynomial_ring=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke_sage_rings_polynomial_polynomial_ring.log