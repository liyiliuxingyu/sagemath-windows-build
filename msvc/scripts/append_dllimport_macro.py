p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_msvc_compat.h'
t = open(p, encoding='utf-8').read()
if 'NATIVE_WIN_EXTERN_DLLIMPORT' not in t:
    t += chr(10) + '/* [local native-Windows port] Sage extension modules link against libgap.dll;' + chr(10)
    t += '   without dllimport, MSVC resolves exported data symbols (ElmListFuncs,' + chr(10)
    t += '   GAP_True, ...) through a local thunk and code reads garbage. */' + chr(10)
    t += '#define NATIVE_WIN_EXTERN_DLLIMPORT 1' + chr(10)
    t += '#define extern extern __declspec(dllimport)' + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('macro appended')
else:
    print('already present')