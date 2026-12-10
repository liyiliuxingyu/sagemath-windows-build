p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\limit.lisp"
t = open(p, encoding="latin-1").read()
old1 = "#$%pi/2$"
new1 = "(div '$%pi 2)"
old2 = "#$-%pi/2$"
new2 = "(mul -1 (div '$%pi 2))"
n = 0
if old1 in t:
    t = t.replace(old1, new1)
    n += 1
if old2 in t:
    t = t.replace(old2, new2)
    n += 1
open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
print("replacements:", n)
