import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
libs = [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.lib', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libkernel.lib']
keys = ['do_shutdown','defer_shutdown','File_Profiling','wFunctional','siCntrlc','p_Setm_General','irrCharSeries','socket','waitpid']
for lib in libs:
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    print('===', lib.split(chr(92))[-1])
    for k in keys:
        hits = []
        for l in out.splitlines():
            if k in l and 'External' in l and '|' in l:
                hits.append(l.split('|')[-1].strip())
        if hits: print(' ', k, '->', hits[:3])