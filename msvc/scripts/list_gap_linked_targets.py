import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\build.ninja"
t = open(p, encoding="utf-8", errors="replace").read()
targets = set()
lines = t.split("\n")
for i, ln in enumerate(lines):
    if "gap-msvc/libgap.lib" in ln:
        j = i
        while j >= 0 and not lines[j].startswith("build "):
            j -= 1
        if j >= 0:
            m = re.match(r"build ([^:]+):", lines[j])
            if m:
                targets.add(m.group(1).strip())
print("\n".join(sorted(targets)))
print("TOTAL", len(targets))
