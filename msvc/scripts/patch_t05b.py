p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\meson.build"
t = open(p, encoding="utf-8").read()
old = """  ecl = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/ecl'],
    link_args: ['D:/sn/winports/ecl/ecl.lib'],
  )"""
new = """  ecl = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/ecl',
                   '/FID:/sn/singular-port/ecl_win_compat.h'],
    link_args: ['D:/sn/winports/ecl/ecl.lib'],
  )"""
assert old in t
t = t.replace(old, new, 1)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("ecl compat header wired")
