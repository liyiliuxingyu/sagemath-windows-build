import os
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src\fflas-ffpack-2.5.0"
# list dirs and source counts excluding tests/examples/benchmarks/doc/autotune
for dirpath, dirs, files in os.walk(root):
    rel = os.path.relpath(dirpath, root)
    if any(rel.startswith(x) for x in ("tests", "examples", "benchmarks", "doc", "autotune", ".git")):
        continue
    srcs = [f for f in files if f.endswith((".c", ".cpp", ".cc"))]
    if srcs:
        print(rel, "::", srcs[:12], "count", len(srcs))
