p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_lcalc.bat"
t = open(p, encoding="ascii").read()
t = t.replace("/W0 /D_CRT_SECURE_NO_WARNINGS /I.", "/W0 /D_CRT_SECURE_NO_WARNINGS /DPRECISION_DOUBLE /I.")
open(p, "w", encoding="ascii", newline=chr(13)+chr(10)).write(t)
print("PRECISION_DOUBLE added")
