p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\iostream.c"
t = open(p, encoding="utf-8").read()
if "#include <stdio.h>" not in t:
    t = t.replace("#include <windows.h>\n#include <io.h>", "#include <windows.h>\n#include <stdio.h>\n#include <io.h>", 1)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("stdio.h added")
else:
    print("already")
