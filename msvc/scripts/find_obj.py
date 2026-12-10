import subprocess, glob, os
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
objs = glob.glob(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\Singular\obj\*.obj')
for o in objs:
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + o + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    defs = [l for l in out.splitlines() if 'External' in l and '|' in l and l.split('|')[-1].strip() in ('File_Profiling','File_Log','File_Log_written','do_shutdown','defer_shutdown','wFunctional','siCntrlc')]
    if defs:
        print(os.path.basename(o))
        for d in defs: print('  ', d.strip()[:120])