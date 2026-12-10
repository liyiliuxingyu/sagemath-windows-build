@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
dumpbin /nologo /dependents libgap.dll > libgap_deps.txt 2>&1
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\libs\gap\libgap.cp312-win_amd64.pyd" > libgap_pyd_deps.txt 2>&1
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\groups\matrix_gps\group_element_gap.cp312-win_amd64.pyd" > groupel_pyd_deps.txt 2>&1
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\groups\matrix_gps\group_element.cp312-win_amd64.pyd" > groupel2_pyd_deps.txt 2>&1
