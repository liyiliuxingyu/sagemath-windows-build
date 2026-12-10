p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\builders.py'
t = open(p, encoding='utf-8').read()
t = t.replace(r"r'D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\tex-alt\\bin\\latexmk_lite.py'", r"r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\bin\latexmk_lite.py'")
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print([l for l in t.splitlines() if 'latexmk_lite' in l])
