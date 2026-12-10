@echo off
set "ENV=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
set "NM=%ENV%\Library\bin\llvm-nm.exe"
cd /d "%ENV%\Library\lib"
"%NM%" --defined-only -g m4ri.lib > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_syms_new.txt 2> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_syms_new.err
"%NM%" --defined-only -g m4ri.lib.bak > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_syms_bak.txt 2> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_syms_bak.err
echo NEW=%ERRORLEVEL%
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
powershell -NoProfile -Command "$a = Get-Content m4ri_syms_new.txt | ForEach-Object { ($_ -split '\s+')[-1] } | Sort-Object; $b = Get-Content m4ri_syms_bak.txt | ForEach-Object { ($_ -split '\s+')[-1] } | Sort-Object; Compare-Object $a $b | Select-Object -First 40 | Format-Table -AutoSize" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_symdiff.txt 2>&1
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_symdiff.txt
