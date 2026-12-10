p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat"
t = open(p, encoding="latin-1").read()
needle = 'set "LDFLAGS="'
if "call \"C:\\Program Files (x86)\\Microsoft Visual Studio\\2019\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat\" >nul 2>&1" not in t:
    t = t.replace(needle, 'call "C:\\Program Files (x86)\\Microsoft Visual Studio\\2019\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul 2>&1' + chr(13) + chr(10) + needle, 1)
    open(p, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t)
    print("run_fullbuild: vcvars after activate added")
else:
    print("already has second vcvars")

p2 = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\clear_linkargs_build.bat"
t2 = open(p2, encoding="latin-1").read()
if 'call "C:\\Program Files (x86)\\Microsoft Visual Studio\\2019\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul' not in t2.split('activate.bat')[1]:
    t2 = t2.replace('set "LDFLAGS="', 'call "C:\\Program Files (x86)\\Microsoft Visual Studio\\2019\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul' + chr(13) + chr(10) + 'set "LDFLAGS="', 1)
    open(p2, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t2)
    print("clear_linkargs: second vcvars added")
else:
    print("clear_linkargs already")
