p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gp.py"
t = open(p, encoding="utf-8").read()
old = """                _cand = r"D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\pari-galdata\\data\\galdata\""""
new = """                _cand = "D:/sn/winports/pari-data/share/pari\""""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("gp.py galdata candidate patched")
else:
    print("pattern not found")
