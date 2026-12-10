p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\cli\__init__.py'
t = open(p, encoding='utf-8').read()
marker = 'def main() -> int:\n    input_args = sys.argv[1:]\n'
assert marker in t, 'cli marker missing'
insert = '''    # [local native-Windows patch] the POSIX ``sage`` wrapper dispatches\n    # ``sage -t`` to ``python -m sage.doctest``; provide the same here so\n    # that ``sage -t`` works on a native Windows install.  The parallel\n    # doctest forker needs os.fork/multiprocessing "fork", so we default\n    # to the in-process serial dispatcher on Windows.\n    if sys.platform == 'win32' and input_args and input_args[0] in (\n            '-t', '--test', '-bt'):\n        from sage.doctest.__main__ import main as doctest_main\n        rest = list(input_args[1:])\n        if not any(a in ('-p', '--parallel') for a in rest):\n            rest = ['--serial'] + rest\n        sys.argv = ['sage.doctest'] + rest\n        return doctest_main()\n'''
if 'local native-Windows patch] the POSIX' not in t:
    t = t.replace(marker, marker + insert, 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(t)
    print('patched cli -t')
else:
    print('cli already patched')

p2 = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py'
t2 = open(p2, encoding='utf-8').read()
m2 = '    def dispatch(self):\n'
assert m2 in t2, 'forker dispatch marker missing'
if 'return self.serial_dispatch()  # win32-forced' not in t2:
    idx = t2.index(m2) + len(m2)
    # find end of the docstring after def dispatch
    ds = t2.index('"""', idx)
    de = t2.index('"""', ds + 3) + 3
    t2 = t2[:de] + '\n        # [local native-Windows patch] no fork/multiprocessing fork on Windows:\n        # always use the in-process serial dispatcher.\n        if sys.platform == \'win32\':\n            return self.serial_dispatch()  # win32-forced' + t2[de:]
    open(p2, 'w', encoding='utf-8', newline='\n').write(t2)
    print('patched forker dispatch')
else:
    print('forker already patched')
