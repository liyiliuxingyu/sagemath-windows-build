# 1) defsystem ECL binary extension: fas -> fasc
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\lisp-utils\defsystem.lisp"
t = open(p, encoding="latin-1").read()
old = '#+ECL                                ("lsp"  . #+msvc "obj" #-msvc "fas")'
new = '#+ECL                                ("lsp"  . #+msvc "obj" #-msvc "fasc")'
if "fasc" not in t:
    assert old in t, "defsystem extension line not found"
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("defsystem ECL binary extension -> fasc")
else:
    print("defsystem already")

# 2) maxima do-compile-ecl: output type fasc
p2 = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t2 = open(p2, encoding="latin-1").read()
if ':type "fasc"' not in t2:
    t2 = t2.replace(':type "fas"', ':type "fasc"')
    open(p2, "w", encoding="latin-1", newline=chr(10)).write(t2)
    print("maxima.system output type -> fasc")
else:
    print("maxima.system already")
