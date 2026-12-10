import os, glob
env = os.environ.get('CONDA_PREFIX', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev')
for exe in ['ecl.exe','gcc.exe','g++.exe','7z.exe','bash.exe','make.exe','ninja.exe','cmake.exe','perl.exe']:
    found = []
    for d in [os.path.join(env,'Library','bin'), os.path.join(env,'Library','mingw-w64','bin'),
              os.path.join(env,'Library','usr','bin'), os.path.join(env,'Scripts'), env]:
        p2 = os.path.join(d, exe)
        if os.path.isfile(p2): found.append(p2)
    print(exe, '->', found)
lib = os.path.join(env,'Library','lib')
for pat in ['*blas*','*lapack*','*ecl*','*gc*']:
    print(pat, [os.path.basename(x) for x in glob.glob(os.path.join(lib,pat))][:10])
print('lib/ecl exists:', os.path.isdir(os.path.join(env,'lib','ecl')), os.listdir(os.path.join(env,'lib','ecl'))[:10] if os.path.isdir(os.path.join(env,'lib','ecl')) else '')
# winports ecl dir
wp = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl'
if os.path.isdir(wp):
    for root, dirs, files in os.walk(wp):
        for f in files:
            if f.lower() in ('ecl.exe','ecl.dll','libecl.dll','libecl.dll.a'):
                print('WINPORTS ECL:', os.path.join(root,f))
        if root.count(os.sep) - wp.count(os.sep) > 2: dirs[:] = []
# bin dir of env listing of notable binaries
b = os.path.join(env,'bin')
print('env/bin count:', len(os.listdir(b)) if os.path.isdir(b) else 'none')
print('env/bin sample:', [x for x in os.listdir(b) if any(k in x.lower() for k in ('ecl','gcc','make','python','sage','gap','singular'))][:20])
print('Scripts sample:', [x for x in os.listdir(os.path.join(env,'Scripts')) if any(k in x.lower() for k in ('sage','ecl','regina','khoca'))][:20])
# mip file
for cand in ['mip.py','mip.pyx']:
    p = os.path.join(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\numerical', cand)
    print(cand, os.path.isfile(p))
