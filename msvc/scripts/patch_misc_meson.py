p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\meson.build'
t = open(p, encoding='utf-8').read()
old = "  'sage_ostools.pyx'," + chr(10)
new = "  'sage_ostools.py'," + chr(10) + "  'sage_ostools.pyx'," + chr(10)
assert old in t, 'marker missing'
if "'sage_ostools.py'," not in t:
    t = t.replace(old, new, 1)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('meson.build patched')
else:
    print('already patched')
