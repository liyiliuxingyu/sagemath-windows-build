p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\conf.py'
t = open(p, encoding='utf-8').read()
old = "latex_engine = 'lualatex'"
new = "# [local native-Windows patch] allow selecting the LaTeX engine (MiKTeX\n# portable works best with pdflatex/xelatex here; lualatex hits a\n# polyglossia/babel version mismatch in the bundled package set).\nlatex_engine = os.environ.get('SAGE_LATEX_ENGINE', 'lualatex')"
assert old in t
if 'SAGE_LATEX_ENGINE' not in t:
    t = t.replace(old, new, 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(t)
    print('patched conf.py latex_engine env override')
else:
    print('already patched')
