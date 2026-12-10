import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
libs = ['libSingular','libkernel','libpolys','factory','singular_resources']
for l in libs:
    lib = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\' + l + '.lib'
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    hits = [x.rstrip() for x in out.splitlines() if 'componentsExternal' in x]
    print(l, hits)