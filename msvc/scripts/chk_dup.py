import subprocess
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
libs = [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libSingular.lib', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libkernel.lib', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libpolys.lib', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\factory.lib']
for lib in libs:
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && lib /nologo /LIST "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
    hits = [l.strip() for l in (p.stdout or '').splitlines() if 'simpleideals' in l.lower()]
    print(lib.split('\\')[-1], hits)
obj = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild\obj\polys_simpleideals.obj'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /disasm "' + obj + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
i = out.find('idInit')
print(out[max(0,i-200):i+2500])