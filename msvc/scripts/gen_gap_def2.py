import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\symbols.txt"
names = set()
pat = re.compile(r"\| (\S+)\s*$")
for line in open(p, encoding="utf-8", errors="replace"):
    if "UNDEF" in line:
        continue
    # dumpbin symbol lines: "00A 00000000 SECT3  notype       External     | NAME"
    if "External" not in line:
        continue
    m = pat.search(line)
    if not m:
        continue
    name = m.group(1)
    if name.startswith("__imp_") or name.startswith("$") or name.startswith("."):
        continue
    if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", name):
        continue
    names.add(name)
with open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap_native.def", "w", encoding="ascii", newline=chr(10)) as f:
    f.write("LIBRARY libgap.dll" + chr(10) + "EXPORTS" + chr(10))
    for n in sorted(names):
        f.write("  " + n + chr(10))
print("external def written:", len(names))
