import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\sirocco\sirocco.cpp"
t = open(p, encoding="latin-1").read()
pat = re.compile(r"^(\s*)([A-Za-z_]\w*(?:<[^;>]+>)?)\s+(\w+)\[([^\]]+)\];", re.M)
def repl(m):
    return m.group(1) + "std::vector<" + m.group(2) + "> " + m.group(3) + "(" + m.group(4) + ");"
new, n = pat.subn(repl, t)
open(p, "w", encoding="latin-1", newline=chr(10)).write(new)
print("sirocco.cpp VLA replacements:", n)
import shutil
shutil.copy2(p, r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\src\libsirocco-2.1.1\lib\sirocco.cpp")
print("copied patched cpp to pkg")
