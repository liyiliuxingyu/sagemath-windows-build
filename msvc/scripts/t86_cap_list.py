import json
d = json.load(open(r"D:\sn\singular-port\capability_matrix.json"))
absents = sorted(d["absent"])
print("absent count:", len(absents))
for a in absents:
    print(a)
