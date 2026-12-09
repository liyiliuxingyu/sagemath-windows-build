import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
dll = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\\Library\\bin\\libgmp-10.dll'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /exports "' + dll + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
hits = [l.strip() for l in out.splitlines() if 'divide' in l or 'overflow' in l]
print('hits:', hits[:20])
print('err:', (p.stderr or '')[:200])