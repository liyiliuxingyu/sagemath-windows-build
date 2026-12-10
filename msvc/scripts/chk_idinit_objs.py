import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
for obj in [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\probe_simpleideals.obj', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild\obj\polys_simpleideals.obj']:
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /disasm "' + obj + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    i = out.find('?idInit@@')
    print('====', obj)
    print(out[i:i+1400] if i>=0 else 'idInit not found; len=' + str(len(out)))