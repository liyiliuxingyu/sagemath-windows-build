p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\bin\latexmk_lite.py'
t = open(p, encoding='utf-8').read()
old = """def find_engine():
    for name in ('lualatex', 'pdflatex', 'xelatex'):"""
new = """def find_engine():
    # honour the engine requested by sage_docbuild (SAGE_LATEX_ENGINE)
    requested = os.environ.get('SAGE_LATEX_ENGINE', '').strip()
    order = [requested] if requested else []
    order += ['lualatex', 'pdflatex', 'xelatex']
    for name in order:
        if not name:
            continue"""
assert old in t
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('patched engine selection')
