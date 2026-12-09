import subprocess, glob, os
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
pyds = glob.glob(r'D:\sn\sage-10.10\build\cp312\src\sage\libs\singular\*.pyd') + glob.glob(r'D:\sn\sage-10.10\build\cp312\src\sage\rings\polynomial\multi_polynomial*.pyd') + glob.glob(r'D:\sn\sage-10.10\build\cp312\src\sage\matrix\matrix_mpolynomial_dense*.pyd')
pat = 0
for pyd in pyds:
    if not os.path.exists(pyd): continue
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /imports "' + pyd + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    cur = ''
    datas = []
    for l in out.splitlines():
        if 'libSingular.dll' in l: cur = 'libSingular'
        if 'Dump of file' in l: cur = ''
        if cur == 'libSingular' and ('@@3' in l or ' @' in l) and ('data' in l.lower() or '?' in l):
            datas.append(l.strip())
    print(os.path.basename(pyd), len(datas))
    for d in datas[:8]: print('   ', d[:120])