p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_doctest_baseline.py"
t = open(p, encoding="utf-8").read()
old = """            m = re.search(r"\\[(\\d+) tests?, (\\d+) failures?", out)
            tests = int(m.group(1)) if m else None
            fails = int(m.group(2)) if m else None"""
new = """            m = re.search(r"\\[(\\d+) tests?", out)
            tests = int(m.group(1)) if m else None
            mf = re.search(r"(\\d+) failures?", out)
            fails = int(mf.group(1)) if mf else (0 if status == "ok" else None)"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("parse regex fixed")
else:
    print("pattern not found")
