p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
t = open(p, encoding="latin-1").read()
if "set \"LIB=" not in t:
    t = t.replace('set "PYTHONUTF8=1"', 'set "LIB=%CONDA_PREFIX%\\Library\\lib;%LIB%"' + chr(10) + 'set "INCLUDE=%CONDA_PREFIX%\\Library\\include;%INCLUDE%"' + chr(10) + 'set "PYTHONUTF8=1"', 1)
    open(p, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t)
    print("LIB/INCLUDE added to env_sage_dev.bat")
else:
    print("already")
