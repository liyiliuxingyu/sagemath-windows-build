p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
line = "    sage -t --windows-isolated --isolated-timeout 600 --isolated-jobs 2 FILE1 FILE2   :: 每文件独立进程 doctest（超时/并发）"
if "windows-isolated" not in t:
    t = t.rstrip() + chr(10) + line + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("appended")
else:
    print("already present")
