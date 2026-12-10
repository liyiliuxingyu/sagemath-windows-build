import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
lib = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\omalloc.lib'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
for k in [' _omAlloc', ' _omFree', ' omAlloc', ' omFree', ' omAllocBin', ' omFreeBin', ' omAlloc0', ' omRealloc']:
    hits = [l.strip() for l in out.splitlines() if k in (' ' + l.split('|')[-1].strip() if '|' in l else '')]
    print(repr(k), len(hits), hits[:2])