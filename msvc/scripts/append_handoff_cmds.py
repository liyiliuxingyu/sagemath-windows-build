p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "sage -n jupyter" not in t:
    t = t.rstrip() + chr(10) + "    sage -n jupyter                                      :: 启动 Jupyter 服务器（需 jupyterlab/notebook）" + chr(10)
    t += "    python D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\singular-port\\build_docs_batch.py pdf reference/spkg   :: 参考手册 PDF 构建" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("commands appended")
else:
    print("already present")
