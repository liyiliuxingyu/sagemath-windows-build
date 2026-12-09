@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
echo === re-apply editable-loader patch (import speed) ===
python patch_editable_loader.py
echo === re-register manual LinBox modules in the editable install plan ===
python patch_install_plan_linbox.py
echo === install Singular gftables (factory GF tables) ===
cmd /c install_gftables.bat
echo === port.py doctor ===
python port.py doctor
echo === port.py verify --quick ===
python port.py verify --quick
echo === check_final.py ===
set "CHECK_TIMEOUT=300"
python -u check_final.py
echo === doctest sample ===
python -u run_doctest_baseline.py --include src/sage/misc/prandom.py --timeout 600 --tag verify --rerun-failed
echo VERIFY_ALL_DONE
