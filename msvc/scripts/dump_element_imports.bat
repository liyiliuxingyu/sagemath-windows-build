@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /imports "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\libs\gap\element.cp312-win_amd64.pyd" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\element_imports.txt" 2>&1
echo RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\element_imports.txt"
