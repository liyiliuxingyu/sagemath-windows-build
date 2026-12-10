p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\geometry\polyhedron\palp_database.py'
t = open(p, encoding='utf-8').read()
old = 'from sage.interfaces.process import terminate'
new = '''if sys.platform == 'win32':
    # [local native-Windows patch] sage.interfaces.process is a POSIX-only
    # cython module; PALP only needs a terminate() context manager.
    from contextlib import contextmanager

    @contextmanager
    def terminate(p):
        try:
            yield p
        finally:
            try:
                p.terminate()
            except OSError:
                pass
            p.wait()
else:
    from sage.interfaces.process import terminate'''
assert old in t
if 'local native-Windows patch] sage.interfaces.process is a POSIX-only' not in t:
    t = t.replace(old, new, 1)
    if '\nimport sys' not in t:
        t = t.replace('import os\n', 'import os\nimport sys\n', 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(t)
    print('patched palp_database terminate')
else:
    print('already patched')
