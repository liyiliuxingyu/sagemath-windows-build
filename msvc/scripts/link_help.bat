@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
link /? > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\link_help.txt" 2>&1
findstr /i "MAPINFO MAP" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\link_help.txt" >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\link_help.txt" 2>&1
