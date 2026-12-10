p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\libgap.pyx"
t = open(p, encoding="utf-8").read()
old = """            sage: libgap(Matrix(F, [[a]]))                                              # needs sage.rings.finite_rings"""
new = """            sage: libgap(Matrix(F, [[a]]))                                              # needs sage.libs.linbox"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("libgap.pyx givaro doctest tagged sage.libs.linbox")
else:
    print("pattern not found")
