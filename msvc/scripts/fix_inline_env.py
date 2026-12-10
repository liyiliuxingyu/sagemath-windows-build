import os, re
w = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src"
# list inline function definitions at start of line in .c files
count = 0
for fn in os.listdir(w):
    if not fn.endswith(".c"):
        continue
    p = os.path.join(w, fn)
    t = open(p, encoding="utf-8", errors="replace").read()
    t2 = re.sub(r"(?m)^inline\s+", "", t)
    if t2 != t:
        open(p, "w", encoding="utf-8", newline=chr(10)).write(t2)
        count += 1
        print("patched inline in", fn)
print("inline files patched:", count)

# add environ definitions to shims.c
p = os.path.join(w, "shims.c")
t = open(p, encoding="utf-8").read()
if "char **environ" not in t:
    t += chr(10) + "char **environ = 0;" + chr(10) + "char ***_environ = 0;" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("environ added")
