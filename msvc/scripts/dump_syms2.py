import subprocess, re
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
libs = [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.lib', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib']
keys = ['File_Profiling','do_shutdown','wFunctional','siCntrlc']
for lib in libs:
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    cur = ''
    print('===', lib.split(chr(92))[-1])
    for l in out.splitlines():
        m = re.search(r'\(([^)]+)\)$', l.strip())
        if 'COFF SYMBOL TABLE' in l or l.strip().startswith('Dump of file'): cur = l.strip()
        if any(k in l for k in keys) and ('External' in l):
            print(' ', l.strip()[:150])