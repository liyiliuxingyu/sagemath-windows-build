import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
lib = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib\m4ri.lib'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
print(p.stdout)
p2 = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /headers "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
print((p2.stdout or '')[:1500])