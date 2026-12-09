import os
files = [r'D:\\sn\\singular-port\\FINAL_REPORT.md', r'D:\\sn\\singular-port\\DELIVERABLES.md', r'D:\\sn\\singular-port\\HANDOVER.md']
ad = open(r'D:\\sn\\singular-port\\final_update.md', encoding='utf-8').read()
for p in files:
    if not os.path.exists(p):
        continue
    t = open(p, encoding='utf-8').read()
    if 'Update 2026-12-07 (task board T33+ complete)' in t:
        print('already:', p)
        continue
    t = t.rstrip() + chr(10)*2 + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('updated:', p)