p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\meson.build'
t = open(p, encoding='utf-8').read()
old = "      '/FID:/sn/singular-port/gap_msvc_compat.h',"
new = "      '/FID:/sn/singular-port/gap_msvc_compat.h'," + chr(10) + "      '-DGAP_USE_DLL_IMPORTS',"
if '-DGAP_USE_DLL_IMPORTS' in t:
    print('already')
else:
    t = t.replace(old, new, 1)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('meson compile args patched')