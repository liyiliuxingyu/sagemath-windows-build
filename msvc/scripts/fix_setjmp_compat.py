p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include\gap_msvc_compat.h'
t = open(p, encoding='utf-8', errors='replace').read()
old = '#define _longjmp longjmp' + chr(10) + '#define _setjmp setjmp'
new = ('/* [local native-Windows port] Force the MSVC CRT setjmp/longjmp family.' + chr(10) +
       '   Clang otherwise may use its own __builtin_setjmp layout, which is' + chr(10) +
       '   incompatible with the _setjmp buffers created by MSVC-compiled' + chr(10) +
       '   code (e.g. the Sage Cython extension modules). */' + chr(10) +
       '#define setjmp _setjmp' + chr(10) +
       '#define longjmp _longjmp')
if old in t:
    t = t.replace(old, new)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('setjmp compat fixed')
elif 'define setjmp _setjmp' in t:
    print('already fixed')
else:
    print('pattern not found; searching...')
    for line in t.split(chr(10)):
        if 'setjmp' in line or 'longjmp' in line:
            print(repr(line))