import glob, os, re, collections
bats = glob.glob(r"D:\sn\singular-port\*.bat")
srcs = collections.defaultdict(dict)  # subproject -> src path -> (obj, cmd)
for b in bats:
    try:
        txt = open(b, encoding="utf-8", errors="replace").read()
    except Exception:
        continue
    for line in txt.splitlines():
        if "clang-cl" not in line or " /c " not in line:
            continue
        m = re.search(r'"(D:\\sn\\sage-10\.10\\subprojects\\singular\\([^"]+))"\s+/Fo"?([^"]+?)"?\s', line)
        if not m:
            m = re.search(r'(D:\\sn\\sage-10\.10\\subprojects\\singular\\([^ ]+\.(?:cc|c)))\s+/Fo([^ ]+)', line)
        if not m:
            continue
        src = m.group(1)
        rel = m.group(2)
        obj = m.group(3)
        proj = rel.split("\\")[0]
        srcs[proj][src] = (obj, line.strip(), os.path.basename(b))
for proj in sorted(srcs):
    print(proj, "unique sources:", len(srcs[proj]))
# check coverage vs actual .cc files
root = r"D:\sn\sage-10.10\subprojects\singular"
for proj in ("libpolys", "kernel", "Singular"):
    actual = set()
    for dirpath, dirs, files in os.walk(os.path.join(root, proj)):
        for f in files:
            if f.endswith(".cc"):
                actual.add(os.path.join(dirpath, f))
    covered = set(srcs.get(proj, {}))
    print(proj, "actual:", len(actual), "covered:", len(covered), "missing:", len(actual - covered))
    miss = sorted(x.replace(root + "\\", "") for x in (actual - covered))
    print("  missing examples:", miss[:12])
