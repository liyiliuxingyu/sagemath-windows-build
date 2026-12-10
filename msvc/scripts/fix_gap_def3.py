import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap_native.def"
t = open(p, encoding="ascii").read()
bad = ["EXEC_STAT", "MarkBag", "ValGVar"]
for b in bad:
    t = re.sub(r"^\s+" + b + r"\s*$\n", "", t, flags=re.M)
open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("removed missing exports")
