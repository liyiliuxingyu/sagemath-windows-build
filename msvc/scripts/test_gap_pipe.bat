@echo off
cd /d D:\sn\winports\gap-msvc
echo 1+1; > pexpect_input.txt
echo \$sage1:=1+1;; >> pexpect_input.txt
echo quit; >> pexpect_input.txt
type pexpect_input.txt
gap.exe -A -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -b -p -T -E < pexpect_input.txt > gap_pexpect_pipe.log 2>&1
echo RC=%ERRORLEVEL% >> gap_pexpect_pipe.log
