
import re
for path in (r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\external.py',
             r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py'):
    t = open(path, encoding='utf-8').read()
    has_import = re.search(r'^\s*import sys\b', t, re.M) is not None
    uses_sys = re.search(r'\bsys\.', t) is not None
    print(path.split('\\')[-1], 'has_import=', has_import, 'uses_sys=', uses_sys)
    if uses_sys and not has_import:
        m = re.search(r'^import ', t, re.M)
        idx = m.start() if m else 0
        t = t[:idx] + 'import sys\n' + t[idx:]
        open(path, 'w', encoding='utf-8', newline='\n').write(t)
        print('  -> added import sys')
