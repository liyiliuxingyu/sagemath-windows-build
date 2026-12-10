p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\update_handoff2.py'
t = open(p, encoding='utf-8').read()
t = t.replace("end = t.find('## 六、'", "end = t.find('## 六、')")
t = t.replace("old_prompt_end = t.find('## 八、'", "old_prompt_end = t.find('## 八、')")
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('fixed parens')
