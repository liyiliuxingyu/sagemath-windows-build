def patch(path, old, new, label):
    t = open(path, encoding='utf-8').read()
    if new in t:
        print(label, 'already patched')
        return
    assert old in t, label + ': marker missing'
    t = t.replace(old, new, 1)
    open(path, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print(label, 'patched')

base = r'D:\\sn\\sage-10.10\\src\\sage\\interfaces\\meson.build'.replace(chr(92)*2, chr(92))
patch(base,
      "  'process.pxd'," + chr(10),
      "  'process.py'," + chr(10) + "  'process.pxd'," + chr(10),
      'interfaces/meson.build')

allp = r'D:\\sn\\sage-10.10\\src\\sage\\all.py'.replace(chr(92)*2, chr(92))
t = open(allp, encoding='utf-8').read()
line = '    "sage.interfaces.process",                # POSIX process helpers' + chr(10)
if line in t:
    t = t.replace(line, '', 1)
    open(allp, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('all.py stub removed')
else:
    print('all.py stub line not found (may already be removed)')
