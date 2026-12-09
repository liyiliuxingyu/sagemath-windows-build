import subprocess, os
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
libs = [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\gmp.lib', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\mpir.lib']
for lib in libs:
    if not os.path.exists(lib): print('missing', lib); continue
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    hits = [l.strip() for l in out.splitlines() if ('__gmp_version' in l or '__mpir_version' in l) and 'External' in l]
    print(os.path.basename(lib), hits[:4])