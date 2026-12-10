p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\ecm\config.h"
t = open(p, encoding="ascii").read()
if "PACKAGE_BUGREPORT" not in t:
    t += '#define PACKAGE_BUGREPORT "https://gitlab.inria.fr/zimmerma/ecm"' + chr(10)
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
    print("PACKAGE_BUGREPORT added")
