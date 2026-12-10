import json
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\meson-info\intro-install_plan.json"
plan = json.load(open(p, encoding="utf-8"))
print("top-level keys:", list(plan)[:5])
hits = []
def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str) and ("sage_ostools.py" in k or ("process.py" in k and "interfaces" in k)):
                hits.append((path + "/" + k, type(v).__name__))
            walk(v, path + "/" + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk(v, path + "[%d]" % i)
walk(plan)
for h in hits[:10]:
    print(h)
print("hits:", len(hits))
