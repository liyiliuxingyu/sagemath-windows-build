import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\symbols_exact.txt"
names = set()
pat = re.compile(r"\| (\S+)\s*$")
for line in open(p, encoding="utf-8", errors="replace"):
    if "UNDEF" in line or "External" not in line:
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
names.update(["GAP_True", "GAP_False", "GAP_Fail"])
with open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap_native_exact.def", "w", encoding="ascii", newline=chr(10)) as f:
    f.write("LIBRARY libgap.dll" + chr(10) + "EXPORTS" + chr(10))
    for n in sorted(names):
        f.write("  " + n + chr(10))
print("exact def:", len(names))
