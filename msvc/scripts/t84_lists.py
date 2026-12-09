import re
p = r"D:\sn\singular-port\T59_DOCTEST_CLASSIFICATION.md"
txt = open(p, encoding="utf-8").read()
rows = [l for l in txt.splitlines() if l.startswith("| sage/")]
for cat in ["crash-stack", "crash-av", "timeout", "aborted"]:
    print("=== " + cat)
    for l in rows:
        parts = [x.strip() for x in l.strip("|").split("|")]
        if len(parts) >= 3 and parts[2] == cat:
            print(parts[0], "|", parts[1], "|", parts[3] if len(parts)>3 else "")
