p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gen_gap_def_exact.py"
t = open(p, encoding="utf-8").read()
if "GAP_True" not in t:
    t = t.replace('names.add(name)', 'names.add(name)')
    t = t.replace('with open(r"D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\gap-msvc\\gap_native_exact.def"', 'names.update(["GAP_True", "GAP_False", "GAP_Fail"])' + chr(10) + 'with open(r"D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\gap-msvc\\gap_native_exact.def"')
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("def script patched to pin booleans")
else:
    print("already")
