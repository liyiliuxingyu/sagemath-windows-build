p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\etc\conda\activate.d\zz_offline_tools.bat"
t = open(p, encoding="latin-1").read()
if "MAXIMA_FAS" not in t:
    add = '@REM [STATUS 70] Maxima 5.49.0 built with conda ECL (bytecode fasls)' + chr(10)
    add += 'set "MAXIMA_PREFIX=D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\pkgs\\maxima\\src\\maxima-5.49.0"' + chr(10)
    add += 'set "MAXIMA_FAS=D:/sn/winports/maxima_loader.lisp"' + chr(10)
    add += 'set "MAXIMA_USERDIR=D:/sn/winports/maxima/userdir"' + chr(10)
    add += 'set "MAXIMA_LAYOUT_AUTOTOOLS=false"' + chr(10)
    t = t.rstrip() + chr(10) + add
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("maxima env added")
else:
    print("already")
