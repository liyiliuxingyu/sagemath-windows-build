@echo off
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys
perl "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys\prCopy.pl" > "polys\prCopy.inc"
echo PERL_EXIT=%ERRORLEVEL%
dir polys\prCopy.inc
