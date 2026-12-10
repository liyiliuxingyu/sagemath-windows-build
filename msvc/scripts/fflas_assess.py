import os
base = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src"
for pkg in ("fflas-ffpack-2.5.0", "linbox-1.7.0"):
    root = os.path.join(base, pkg)
    counts = {}
    total = 0
    for dirpath, dirs, files in os.walk(root):
        for f in files:
            ext = os.path.splitext(f)[1].lower()
            if ext in (".cpp", ".c", ".cc", ".h", ".hpp", ".inl", ".tcc"):
                counts[ext] = counts.get(ext, 0) + 1
                total += 1
    print(pkg, "total", total, counts)
    # show top-level
    print(" top:", sorted(os.listdir(root))[:20])
