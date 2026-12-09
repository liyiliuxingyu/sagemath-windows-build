@echo off
set "PATH=%PATH%"
echo [[0,1],[1,1]]X> D:\sn\singular-port\topcom_in.txt
echo X>> D:\sn\singular-port\topcom_in.txt
type D:\sn\singular-port\topcom_in.txt | "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\points2placingtriang.exe" -v
echo RC=%ERRORLEVEL%
