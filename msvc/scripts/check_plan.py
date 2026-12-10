import json
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\meson-info\intro-install_plan.json"
plan = json.load(open(p, encoding="utf-8"))
found = [k for k in plan if k.replace("/", "\\").endswith("interfaces\\process.py")]
print("process.py entries:", found)
found2 = [k for k in plan if k.replace("/", "\\").endswith("misc\\sage_ostools.py")]
print("sage_ostools.py entries:", found2)
