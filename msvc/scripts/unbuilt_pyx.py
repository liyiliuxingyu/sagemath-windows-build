
import os
SRC = r'D:\sn\sage-10.10\src'
BUILD = r'D:\sn\sage-10.10\build\cp312'
built = set()
for root, dirs, files in os.walk(BUILD):
    for f in files:
        if f.endswith('.pyd') or f.endswith('.so'):
            rel = os.path.relpath(os.path.join(root, f), BUILD).replace('\\', '/')
            built.add(rel)
print('compiled extensions:', len(built))
unbuilt = []
for root, dirs, files in os.walk(os.path.join(SRC, 'sage')):
    for f in files:
        if not f.endswith('.pyx'):
            continue
        path = os.path.join(root, f)
        rel = os.path.relpath(path, SRC).replace('\\', '/')
        base = rel[:-4]  # strip .pyx
        candidates = [base + '.cp312-win_amd64.pyd', base + '.pyd',
                      base + '.cp312-win_amd64.so']
        if not any(c in built for c in candidates):
            unbuilt.append(rel)
print('unbuilt .pyx modules:', len(unbuilt))
for u in sorted(unbuilt):
    print('  ' + u)
