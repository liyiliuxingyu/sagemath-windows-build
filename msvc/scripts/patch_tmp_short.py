p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\etc\conda\activate.d\zz_offline_tools.bat"
t = open(p, encoding="latin-1").read()
if "TMP=D:\\t" not in t:
    add = '@REM [STATUS 62] short temp dirs for MSVC distutils in cython() (MAX_PATH)' + chr(10)
    add += 'if not exist "D:\\t" mkdir "D:\\t"' + chr(10)
    add += 'set "TMP=D:\\t"' + chr(10)
    add += 'set "TEMP=D:\\t"' + chr(10)
    t = t.rstrip() + chr(10) + add
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("TMP/TEMP set to D:\\t")
else:
    print("already")
