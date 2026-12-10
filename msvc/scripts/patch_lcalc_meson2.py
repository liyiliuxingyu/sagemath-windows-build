p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\lcalc\meson.build"
t = open(p, encoding="utf-8").read()
old = "    compile_args: ['-I' + 'D:/sn/winports/lcalc/include'],"
new = "    compile_args: ['-I' + 'D:/sn/winports/lcalc/include', '-DPRECISION_DOUBLE'],"
if old in t and "PRECISION_DOUBLE" not in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("PRECISION_DOUBLE added to lcalc dep")
else:
    print("check:", old in t, "PRECISION_DOUBLE" in t)
