import subprocess, re
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
dll = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\m4ri-2.dll'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /exports "' + dll + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
names = []
for l in out.splitlines():
    m = re.match(r'\s*\d+\s+[0-9A-Fa-f]+\s+[0-9A-Fa-f]+\s+(\w+)\s*$', l)
    if m: names.append(m.group(1))
print('exports:', len(names))
with open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri.def', 'w') as f:
    f.write('LIBRARY m4ri-2\nEXPORTS\n')
    for n in names: f.write('    ' + n + '\n')
print('def written')