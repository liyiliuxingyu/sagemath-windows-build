import json
d = json.load(open(r"D:\sn\singular-port\capability_matrix.json", encoding="utf-8"))
print("count:", d.get("count"))
for key in ("present", "absent", "errors"):
    v = d.get(key)
    print(key, len(v) if hasattr(v, "__len__") else v)