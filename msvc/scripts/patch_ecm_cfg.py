p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\ecm\config.h"
t = open(p, encoding="ascii").read()
if "ATTRIBUTE_HOT" not in t:
    t += chr(10) + "/* [local native-Windows patch] no hot attribute support */" + chr(10) + "#define ATTRIBUTE_HOT" + chr(10)
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
    print("ATTRIBUTE_HOT added")
