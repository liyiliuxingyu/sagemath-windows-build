import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
lib = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\omalloc.lib'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
names = set()
for l in out.splitlines():
    if 'External' in l and '|' in l:
        n = l.split('|')[-1].strip()
        if n: names.add(n)
for k in ['_omAlloc','_omAlloc0','_omFree','_omRealloc','_omAllocBin','_omFreeBin','omAlloc','omFree']:
    print(k, k in names)