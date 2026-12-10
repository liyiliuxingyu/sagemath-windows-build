@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m pip show pplpy
python -c "import ppl, os; print(ppl.__file__); print(getattr(ppl,'__version__','?')); print(os.listdir(os.path.dirname(ppl.__file__))[:20])"
