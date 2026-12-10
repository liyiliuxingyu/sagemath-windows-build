p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\lcalc\meson.build"
t = open(p, encoding="utf-8").read()
old = "    compile_args: ['-I' + 'D:/sn/winports/lcalc/include', '-DPRECISION_DOUBLE'],"
new = "    compile_args: ['-I' + 'D:/sn/winports/lcalc/include', '-DPRECISION_DOUBLE', '-D__restrict__=__restrict'],"
if old in t and "__restrict__" not in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("restrict define added")
else:
    print("check:", old in t, "__restrict__" in t)
