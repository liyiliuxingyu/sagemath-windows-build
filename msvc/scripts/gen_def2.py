import subprocess, re, os
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
libs = [
 r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libSingular.lib',
 r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libkernel.lib',
 r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libpolys.lib',
 r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\factory.lib',
 r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\singular_resources.lib',
]
names = {}
for lib in libs:
    p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
    out = p.stdout or ''
    for line in out.splitlines():
        if 'External' not in line or '|' not in line or 'UNDEF' in line:
            continue
        sym = line.split('|')[-1].strip()
        m = re.match(r'^(.*?)\s*\(', sym)
        name = m.group(1).strip() if m else sym
        if not name or name.startswith('__real') or name.startswith('__xmm') or name.startswith('__ymm') or 'componentsExternal' in name:
            continue
        is_func = 'notype ()' in line
        names[name] = names.get(name, True) and (not is_func)
print('total:', len(names), 'data:', sum(1 for v in names.values() if v))
with open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exports.def','w') as f:
    f.write('LIBRARY libSingular\nEXPORTS\n')
    for n in sorted(names):
        f.write('    ' + n + (' DATA' if names[n] else '') + '\n')
print('def written')