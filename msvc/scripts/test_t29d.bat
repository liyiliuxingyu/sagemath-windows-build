@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -c "from sage.repl.ipython_kernel.install import SageKernelSpec; SageKernelSpec.update(); print('kernel spec installed')"
echo REG_EXIT=%ERRORLEVEL%
jupyter kernelspec list
echo LIST_EXIT=%ERRORLEVEL%
type "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\share\jupyter\kernels\sagemath\kernel.json"
