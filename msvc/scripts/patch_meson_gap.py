p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\meson.build"
t = open(p, encoding="utf-8").read()
old = "    link_args: ['D:/sn/winports/gap/lib/libgap.lib'],"
new = "    link_args: ['D:/sn/winports/gap-msvc/libgap.lib'],"
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("meson libgap link path switched to native libgap.lib")
else:
    print("pattern not found")
