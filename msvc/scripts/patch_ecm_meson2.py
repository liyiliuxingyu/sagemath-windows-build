p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\meson.build"
t = open(p, encoding="utf-8").read()
old = "    link_args: ['D:/sn/winports/ecm/lib/ecm.lib'],"
new = "    link_args: ['D:/sn/winports/ecm/lib/ecm.lib', 'D:/sn/winports/pthreads/Library/lib/pthread.lib'],"
if old in t and "pthreads/Library/lib/pthread.lib" not in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("ecm link args updated")
else:
    print("pattern:", old in t)
