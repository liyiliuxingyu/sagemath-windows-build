
import json, os
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
pyfile = os.path.join(envroot, 'Lib', 'site-packages', 'sage', 'env.py')
print('env.py exists:', os.path.exists(pyfile))
text = open(pyfile, encoding='utf-8', errors='replace').read()
for key in ('MATHJAX_DIR', 'POLYTOPE_DATA_DIR', 'SAGE_SHARE'):
    for line in text.splitlines():
        if line.startswith(key):
            print(line)
