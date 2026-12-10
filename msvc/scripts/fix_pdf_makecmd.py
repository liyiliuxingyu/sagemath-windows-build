p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage_docbuild\builders.py'
t = open(p, encoding='utf-8').read()
t = t.replace('''            logger.error(f"stdout from {make_cmd}:\\n{proc.stdout}")''', '''            logger.error(f"stdout from {' '.join(command)}:\\n{proc.stdout}")''')
t = t.replace('''            logger.error(f"stderr from {make_cmd}:\\n{proc.stderr}")''', '''            logger.error(f"stderr from {' '.join(command)}:\\n{proc.stderr}")''')
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('patched error messages')
import re
print('remaining make_cmd refs:', len(re.findall(r'make_cmd', t)))
