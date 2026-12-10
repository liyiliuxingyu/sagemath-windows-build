import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\build.ninja"
lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
hits = [i for i, l in enumerate(lines) if "m4ri.lib" in l]
print("hits:", len(hits))
for i in hits[:15]:
    print(i+1, lines[i][:220])
print("---- targets context ----")
seen = set()
for i in hits:
    j = i
    while j > 0 and not lines[j].startswith("build "):
        j -= 1
    seen.add(lines[j][:160])
for s in sorted(seen):
    print(s)
