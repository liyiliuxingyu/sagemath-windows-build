p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include\gap_msvc_compat.h'
t = open(p, encoding='utf-8', errors='replace').read()
import re
new = '/* [local native-Windows port] Use the MSVC CRT setjmp/longjmp pair.' + chr(10) + '   Do not override them: MSVC setjmp.h maps setjmp to _setjmp and' + chr(10) + '   longjmp is the matching UCRT function. */' + chr(10)
start = t.find('/* [local native-Windows port] Force the MSVC CRT setjmp/longjmp family.')
if start != -1:
    end = t.find('#define longjmp _longjmp', start)
    if end != -1:
        t = t[:start] + new + t[end + len('#define longjmp _longjmp') + 1:]
        open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
        print('replaced setjmp override block')
    else:
        print('end marker missing')
else:
    print('start marker missing; current setjmp lines:')
    for line in t.split(chr(10)):
        if 'setjmp' in line or 'longjmp' in line:
            print(repr(line))