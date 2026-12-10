
t = open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md', encoding='utf-8').read()
i = t.find('## 五、')
j = t.find('## 六、')
print(t[i:j])
print('=' * 70)
s = open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md', encoding='utf-8').read()
for marker in ('## 41. Second-round verification', '### Known limitations'):
    k = s.find(marker)
    if k >= 0:
        print(s[k:k+2500])
        print('-' * 60)
