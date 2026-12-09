import json
rep = json.load(open(r"D:\sn\winports\conda_win64_current.json", encoding="utf-8"))
for section in ("packages", "packages.conda"):
    for fn, meta in rep.get(section, {}).items():
        if meta.get("name") == "ecl":
            print(section, fn, "version:", meta.get("version"), "build:", meta.get("build"))
            break
