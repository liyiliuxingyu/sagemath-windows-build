p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
t = open(p, encoding="latin-1").read()
if 'set "LDFLAGS="' not in t:
    t = t.rstrip() + chr(10) + 'set "LDFLAGS="' + chr(10) + 'set "FFLAGS="' + chr(10)
    open(p, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t)
    print("env_sage_dev LDFLAGS cleared")

p2 = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat"
t2 = open(p2, encoding="latin-1").read()
if 'set "LDFLAGS="' not in t2:
    t2 = t2.replace('call "D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\native\\miniforge3\\condabin\\activate.bat" sage-dev',
                    'call "D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\native\\miniforge3\\condabin\\activate.bat" sage-dev' + chr(13) + chr(10) + 'set "LDFLAGS="', 1)
    open(p2, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t2)
    print("run_fullbuild LDFLAGS cleared")
