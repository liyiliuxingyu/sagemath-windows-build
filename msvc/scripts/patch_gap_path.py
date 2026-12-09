p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\etc\conda\activate.d\zz_offline_tools.bat"
t = open(p, encoding="latin-1").read()
if "%GAP_PREFIX%;%PATH%" not in t:
    t = t.replace("set \"PATH=%GAP_PREFIX%\\bin;%GAP_RUNTIME_BIN%;%PATH%\"",
                  "set \"PATH=%GAP_PREFIX%;%GAP_PREFIX%\\bin;%GAP_RUNTIME_BIN%;%PATH%\"", 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("GAP_PREFIX added to PATH")
else:
    print("already")
