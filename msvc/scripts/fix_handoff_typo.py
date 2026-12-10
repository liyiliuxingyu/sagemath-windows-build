p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
t = t.replace("import 时 доступ sage.functions.other", "import 时访问 sage.functions.other")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("typo fixed")
