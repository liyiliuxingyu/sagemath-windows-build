
import os
import re

# 1) unbuilt cython modules (recompute)
SRC = r'D:\sn\sage-10.10\src'
BUILD = r'D:\sn\sage-10.10\build\cp312'
built = set()
for root, dirs, files in os.walk(BUILD):
    for f in files:
        if f.endswith('.pyd') or f.endswith('.so'):
            built.add(os.path.relpath(os.path.join(root, f), BUILD).replace('\\', '/'))
unbuilt = []
for root, dirs, files in os.walk(os.path.join(SRC, 'sage')):
    for f in files:
        if not f.endswith('.pyx'):
            continue
        rel = os.path.relpath(os.path.join(root, f), SRC).replace('\\', '/')
        base = rel[:-4]
        if not any(('src/' + base + ext) in built for ext in
                   ('.cp312-win_amd64.pyd', '.pyd', '.cp312-win_amd64.so')):
            unbuilt.append(rel)
with open(r'D:\sn\singular-port\unbuilt_modules.txt', 'w', encoding='utf-8') as f:
    f.write('# Cython modules without a compiled extension in this port\n')
    f.write('# (total .pyx: 570, compiled: 535, unbuilt: %d)\n\n' % len(unbuilt))
    for u in sorted(unbuilt):
        f.write(u + '\n')
print('unbuilt modules saved:', len(unbuilt))

# 2) missing features from inventory log
log = open(r'D:\sn\singular-port\feature_inventory.log', encoding='utf-8', errors='replace').read()
missing = []
in_sec = False
for line in log.splitlines():
    if line.startswith('=== MISSING FEATURES'):
        in_sec = True
        continue
    if in_sec and line.startswith('==='):
        break
    if in_sec and line.strip():
        missing.append(line.strip())
with open(r'D:\sn\singular-port\missing_features.txt', 'w', encoding='utf-8') as f:
    f.write('# Sage features not present (is_present() == False)\n')
    f.write('# %d of 138 features\n\n' % len(missing))
    for m in missing:
        f.write(m + '\n')
print('missing features saved:', len(missing))
