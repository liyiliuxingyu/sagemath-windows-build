import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
pyd = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\libs\singular\function.cp312-win_amd64.pyd'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /imports "' + pyd + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
for l in out.splitlines():
    if 'iiRETURNEXPR' in l or 'iiMake_proc' in l or 'libSingular' in l: print(l.rstrip())