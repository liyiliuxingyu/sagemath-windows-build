p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py"
t = open(p, encoding="utf-8").read()
old = '    argv = ["--use-cdns", "--no-prune-empty-dirs", "--no-plot",\n            "--keep-going", "--source", DOCDIR, "-o", DOCDIR, doc, fmt]'
new = ('    # [T21] plots can be enabled with SAGE_DOCS_PLOTS=1\n'
       '    argv = ["--use-cdns", "--no-prune-empty-dirs"]\n'
       '    if not os.environ.get("SAGE_DOCS_PLOTS"):\n'
       '        argv.append("--no-plot")\n'
       '    argv += ["--keep-going", "--source", DOCDIR, "-o", DOCDIR, doc, fmt]')
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("plot switch added")
else:
    print("pattern not found")
