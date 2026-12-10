import re, os
logs = [r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_new_batch1.log", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_new_batch2.log"]
for path in logs:
    if not os.path.exists(path):
        continue
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = re.findall(r"Failed example:", text)
    excs = re.findall(r"^\s*(?:Exception raised:\s*)?([A-Za-z_][A-Za-z0-9_.]*(?:Error|Exception|Exit|Warning|Interrupt)):", text, re.M)
    from collections import Counter
    print(os.path.basename(path), "failures:", len(fails))
    for k, v in Counter(excs).most_common(15):
        print("   ", k, v)
    per = re.findall(r"(\S+)  # (\d+) doctests? failed", text)
    for name, n in per:
        print("   FILE", name, n)
