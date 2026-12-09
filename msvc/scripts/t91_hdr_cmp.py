import os, hashlib
staged = r"D:\sn\winports\gap\include\gap"
src = r"D:\sn\winports\gap-msvc\src"
gsrc = r"D:\sn\winports\gsrc\gap-4.16.1\src"
def h(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()
same = diff = missing_src = 0
diffs = []
for name in sorted(os.listdir(staged)):
    p = os.path.join(staged, name)
    if not os.path.isfile(p) or not name.endswith('.h'):
        continue
    q = os.path.join(src, name)
    if not os.path.exists(q):
        missing_src += 1
        continue
    if h(p) == h(q):
        same += 1
    else:
        diff += 1
        if len(diffs) < 20:
            diffs.append(name)
print("same:", same, "different:", diff, "missing in src:", missing_src)
print("first differing:", diffs)
# also compare staged vs gsrc
same2 = diff2 = missing2 = 0
for name in sorted(os.listdir(staged)):
    p = os.path.join(staged, name)
    if not os.path.isfile(p) or not name.endswith('.h'):
        continue
    q = os.path.join(gsrc, name)
    if not os.path.exists(q):
        missing2 += 1
        continue
    if h(p) == h(q): same2 += 1
    else: diff2 += 1
print("vs gsrc: same", same2, "different", diff2, "missing", missing2)
