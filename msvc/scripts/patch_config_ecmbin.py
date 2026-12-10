p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\config.py.in"
t = open(p, encoding="utf-8").read()
old = 'SAGE_ECMBIN = "@SAGE_ECMBIN@"'
new = 'SAGE_ECMBIN = r"@SAGE_ECMBIN@"'
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("config.py.in patched")
else:
    print("pattern not found; current line:", [l for l in t.split(chr(10)) if "SAGE_ECMBIN" in l])
