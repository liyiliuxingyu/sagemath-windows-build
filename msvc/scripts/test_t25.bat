@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
echo === install pure data package ===
sage -i database_knotinfo
echo INSTALL_RC=%ERRORLEVEL%
echo === compiled package should be a friendly error ===
sage -i gap
echo GAP_RC=%ERRORLEVEL%
echo === nonexistent package ===
sage -i no_such_pkg_xyz
echo NOSUCH_RC=%ERRORLEVEL%
echo === registry ===
type "D:\sn\winports\installed_spkgs.json"
echo === help line ===
sage --help 2>&1 | findstr /C:"-i, --install"
