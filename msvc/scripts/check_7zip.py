import json
rep = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json", encoding="utf-8"))
for section in ("packages", "packages.conda"):
    for fn, meta in rep.get(section, {}).items():
        if meta.get("name") in ("7zip",):
            print(fn, meta.get("version"))
