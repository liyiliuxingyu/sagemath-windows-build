import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\sirocco\sirocco.cpp"
t = open(p, encoding="latin-1").read()
subs = [
    ("(degree, coef)", "(degree, coef.data())"),
    ("(degree, Icoef)", "(degree, Icoef.data())"),
    ("(cdegree, Icoefcomp)", "(cdegree, Icoefcomp.data())"),
    ("nothercomps, othercomponents)", "nothercomps, othercomponents.data())"),
    ("nothercomps, Ihs)", "nothercomps, Ihs.data())"),
]
n = 0
for old, new in subs:
    c = t.count(old)
    if c:
        t = t.replace(old, new)
        n += c
open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
print("arg fixes:", n)
import shutil
shutil.copy2(p, r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\src\libsirocco-2.1.1\lib\sirocco.cpp")
