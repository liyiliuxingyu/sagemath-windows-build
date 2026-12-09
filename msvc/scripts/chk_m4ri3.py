import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
dll = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\m4ri-2.dll'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /exports "' + dll + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
print('len', len(out))
hits = [l.strip() for l in out.splitlines() if 'mzd_init' in l or 'mzd_free' in l or 'mzd_mul_naive' in l or 'mzd_transpose' in l]
print('hits:', hits[:8])
print(out[:1200])