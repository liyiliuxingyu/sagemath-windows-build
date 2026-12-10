import json
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\meson-info\intro-install_plan.json"
plan = json.load(open(p, encoding="utf-8"))
keys = [k for k in plan if "process" in k and k.endswith(".py")]
print("process .py entries:", keys)
keys2 = [k for k in plan if "sage_ostools" in k]
print("sage_ostools entries:", keys2)
