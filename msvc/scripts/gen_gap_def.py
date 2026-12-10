import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\symbols.txt"
names = set()
pat = re.compile(r"\| (\S+)\s*$")
for line in open(p, encoding="utf-8", errors="replace"):
    if "UNDEF" in line:
        continue
    if "External" not in line and "Static" not in line:
        continue
    m = pat.search(line)
    if not m:
        continue
    name = m.group(1)
    if name.startswith("__imp_") or name.startswith("$") or name.startswith("."):
        continue
    if "@" in name or "?" in name:
        continue
    names.add(name)
# only names that look like C identifiers
names = {n for n in names if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", n)}
with open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap_native.def", "w", encoding="ascii", newline=chr(10)) as f:
    f.write("LIBRARY libgap.dll" + chr(10) + "EXPORTS" + chr(10))
    for n in sorted(names):
        f.write("  " + n + chr(10))
print("def written:", len(names))
