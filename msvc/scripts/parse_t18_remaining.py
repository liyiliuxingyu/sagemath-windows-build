import glob, re, os
total_t = total_f = 0
rows = []
for path in sorted(glob.glob(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_*.log")):
    name = os.path.basename(path)[len("t18_src_"):-4].replace("_py", ".py").replace("_pyx", ".pyx")
    txt = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"\[(\d+) tests, (\d+) failures", txt)
    if not m:
        m2 = re.search(r"\[(\d+) tests, ([\d.]+)s wall\]", txt)
        if m2:
            rows.append((name, int(m2.group(1)), 0, "ok"))
            total_t += int(m2.group(1))
            continue
    if m:
        t, f = int(m.group(1)), int(m.group(2))
        rows.append((name, t, f, "failures"))
        total_t += t
        total_f += f
    else:
        rows.append((name, 0, 0, "CRASH/NO-RESULT"))
print("| file | tests | failures | status |")
print("|---|---|---|---|")
for n, t, f, s in rows:
    print("| %s | %d | %d | %s |" % (n, t, f, s))
print("TOTAL", total_t, total_f)
