@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -c "import sage.cli, inspect; print(sage.cli.__file__)"
python -m sage.cli --help > D:\sn\singular-port\sagecli_help.log 2>&1
echo CLI_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\sagecli_help.log
