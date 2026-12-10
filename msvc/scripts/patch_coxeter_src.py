import os
b = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\coxeter3"
# 1) remove duplicate printHeckeElt declaration in files.h
p = os.path.join(b, "files.h")
lines = open(p, encoding="latin-1").read().split(chr(10))
out = []
removed = 0
for line in lines:
    if (removed == 0 and "void printHeckeElt(FILE* file, const H& h, const SchubertContext& p," in line):
        # this is the first declaration; keep it. The second one starts 4 lines later.
        pass
    out.append(line)
# find two identical declarations: easier: replace the duplicated block
text = chr(10).join(out)
block = ("template <class H>" + chr(10)
         + "  void printHeckeElt(FILE* file, const H& h, const SchubertContext& p, " + chr(10)
         + chr(9) + chr(9) + "     const Interface& I, OutputTraits& traits, " + chr(10)
         + chr(9) + chr(9) + "     const Length& l = undef_length);")
count = text.count(block)
print("block count:", count)
if count == 2:
    text = text.replace(block + chr(10), "", 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(text)
    print("duplicate removed")
else:
    print("pattern mismatch, manual check")
# 2) compat header for alternative tokens
hdr = os.path.join(b, "msvc_compat_coxeter.h")
if not os.path.exists(hdr):
    open(hdr, "w", encoding="ascii", newline=chr(10)).write(
        "#pragma once" + chr(10)
        + "// [local native-Windows patch] MSVC does not accept the C++ alternative" + chr(10)
        + "// tokens as keywords by default." + chr(10)
        + "#define not !" + chr(10)
        + "#define and &&" + chr(10)
        + "#define or ||" + chr(10)
        + "#define xor ^" + chr(10))
    print("compat header written")
