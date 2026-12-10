import os
import re

b = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\coxeter3_new"
# 1) directories.h absolute paths
p = os.path.join(b, "directories.h")
t = open(p, encoding="latin-1").read()
t = t.replace("/usr/local/coxeter", "D:/sn/winports/coxeter3/coxeter")
open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
print("directories.h patched")

# 2) remove duplicate printHeckeElt declaration if present
p = os.path.join(b, "files.h")
lines = open(p, encoding="latin-1").read().split(chr(10))
out = []
count = 0
i = 0
removed = 0
while i < len(lines):
    line = lines[i]
    if "void printHeckeElt(FILE* file, const H& h, const SchubertContext& p," in line:
        count += 1
    out.append(line)
    i += 1
print("printHeckeElt decl count:", count)
text = chr(10).join(out)
# if count > 1, remove the second full declaration (4 lines after its template line)
if count > 1:
    pat = re.compile(r"(template <class H>\n\s*void printHeckeElt\(FILE\* file, const H& h, const SchubertContext& p,\n\s*const Interface& I, OutputTraits& traits,\n\s*const Length& l = undef_length\);\n)")
    matches = list(pat.finditer(text))
    if len(matches) >= 2:
        m = matches[1]
        text = text[:m.start()] + text[m.end():]
        removed = 1
    open(p, "w", encoding="latin-1", newline=chr(10)).write(text)
print("duplicate removed:", removed)

# 3) compat header for alternative tokens
hdr = os.path.join(b, "msvc_compat_coxeter.h")
open(hdr, "w", encoding="ascii", newline=chr(10)).write(
    "#pragma once" + chr(10)
    + "// [local native-Windows patch] MSVC does not accept C++ alternative tokens" + chr(10)
    + "#define not !" + chr(10)
    + "#define and &&" + chr(10)
    + "#define or ||" + chr(10)
    + "#define xor ^" + chr(10))
print("compat header written")
