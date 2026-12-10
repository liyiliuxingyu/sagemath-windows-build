p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\builders.py"
t = open(p, encoding="utf-8").read()
old = '                logger.warning(f"LaTeX files can be found in {output_dir}.")'
new = (old + chr(10) +
       "                if os.name == 'nt':" + chr(10) +
       "                    _inject_windows_latex_preamble(output_dir)")
if old in t and new not in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("call inserted")
else:
    print("no-op, old in t:", old in t, "new in t:", new in t)
