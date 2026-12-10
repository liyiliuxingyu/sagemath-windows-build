import re

p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\sirocco\polynomial.hpp"
t = open(p, encoding="latin-1").read()
if "#include <vector>" not in t:
    t = t.replace("#include <iostream>", "#include <iostream>" + chr(10) + "#include <vector>", 1)
pat = re.compile(r"^(\s*)T\s+(\w+)\[([^\]]+)\](?:\s*,\s*(\w+)\[([^\]]+)\])?;", re.M)
def repl(m):
    indent = m.group(1)
    n1, e1 = m.group(2), m.group(3)
    out = [indent + "std::vector<T> " + n1 + "(" + e1 + ");"]
    if m.group(4):
        out.append(indent + "std::vector<T> " + m.group(4) + "(" + m.group(5) + ");")
    return chr(10).join(out)
new, n = pat.subn(repl, t)
open(p, "w", encoding="latin-1", newline=chr(10)).write(new)
print("VLA replacements:", n)
# copy patched header back to feature include dir and pkg dir for reproducibility
import shutil
shutil.copy2(p, r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\src\libsirocco-2.1.1\include\polynomial.hpp")
print("copied patched header to pkg include")
