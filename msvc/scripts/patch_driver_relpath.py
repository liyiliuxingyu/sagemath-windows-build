p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_doctest_baseline.py"
t = open(p, encoding="utf-8").read()
old = """                [sys.executable, "-u", "-m", "sage.doctest", "--serial",
                 os.path.join(SRC, rel.replace("/", os.sep))],"""
new = """                [sys.executable, "-u", "-m", "sage.doctest", "--serial",
                 os.path.relpath(f, SAGE_ROOT)],"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("driver uses relative path")
else:
    print("pattern not found")
