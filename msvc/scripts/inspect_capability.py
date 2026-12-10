import json
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\capability_matrix.json"
d = json.load(open(p))
print("keys:", list(d.keys()))
print("count:", d.get("count"))
print("absent:", d.get("absent"))
print("errors:", d.get("errors"))
print("present sample:", d.get("present")[:3])
