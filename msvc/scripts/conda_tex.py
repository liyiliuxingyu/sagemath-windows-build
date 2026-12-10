
import json, re
rep = json.load(open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json', encoding='utf-8'))
names = set()
for section in ('packages', 'packages.conda'):
    for meta in rep.get(section, {}).values():
        names.add(meta['name'])
for pat in ('tectonic', 'miktex', 'texlive', 'latex', 'perl-win32', 'win32-api'):
    found = sorted(n for n in names if pat in n.lower())
    print(pat, '->', found[:15])
