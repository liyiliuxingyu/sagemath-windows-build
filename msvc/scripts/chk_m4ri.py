import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
lib = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
print('len', len(out))
for k in ['mzd_init','mzd_free','mzd_mul_naive','_mzd_mul_naive','mzd_transpose']:
    hits = [l.strip() for l in out.splitlines() if k in l][:3]
    print(k, hits)