import subprocess, re
vc = r'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
lib = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.lib'
p = subprocess.run('call "' + vc + '" >nul 2>&1 && dumpbin /symbols "' + lib + '"', shell=True, capture_output=True, text=True, errors='replace')
out = p.stdout or ''
member = '?'
for l in out.splitlines():
    if l.startswith('Dump of file'):
        member = l
    if 'UNDEF' in l and 'External' in l and '|' in l:
        sym = l.split('|')[-1].strip()
        if sym in ('File_Profiling','File_Log','File_Log_written','do_shutdown','defer_shutdown','wFunctional','siCntrlc'):
            print(member, '->', sym)