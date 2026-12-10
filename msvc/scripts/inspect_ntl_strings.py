import glob, os
def find(path, needle=b"depends on NTL"):
    try:
        with open(path, "rb") as fh:
            return needle in fh.read()
    except Exception:
        return None
targets = [
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys\obj\polys_clapsing.obj",
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.dll",
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\factory.lib",
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\factory_build\factory_new.lib",
]
for t in targets:
    print(os.path.basename(t), "HAS_MESSAGE" if find(t) else "no_message")
# scan libpolys objects for the message
hits = []
for p in glob.glob(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys\obj\*.obj"):
    if find(p): hits.append(os.path.basename(p))
print("libpolys objs with message:", hits[:10], "count", len(hits))
