p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\meson.build"
t = open(p, encoding="utf-8").read()
old = """    compile_args: [
      '-I' + 'D:/sn/winports/gap/include',
      '-I' + 'D:/sn/winports/gap/include/gap',
    ],
    link_args: ['D:/sn/winports/gap/lib/libgap.lib'],"""
new = """    compile_args: [
      '-I' + 'D:/sn/winports/gap/include',
      '-I' + 'D:/sn/winports/gap/include/gap',
      '/FID:/sn/singular-port/gap_msvc_compat.h',
    ],
    link_args: ['D:/sn/winports/gap/lib/libgap.lib'],"""
if "/FID:/sn/singular-port/gap_msvc_compat.h" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("meson gap compat header wired")
else:
    print("already")
