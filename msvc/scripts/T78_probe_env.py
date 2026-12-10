import os, sys, glob, json, shutil
env = os.environ.get('CONDA_PREFIX', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev')
print('CONDA_PREFIX=', env)
out = {}
# sage env values
try:
    import sage.env as E
    for k in ['SAGE_LOCAL','SAGE_VENV','DOT_SAGE','KENZO_FAS','SAGE_DATA','RUBIKS_BINS_PREFIX','SAGE_LIB']:
        try:
            out[k] = getattr(E, k, '<missing>')
        except Exception as e:
            out[k] = 'ERR %s' % e
except Exception as e:
    out['sage.env import'] = 'ERR %r' % e
print(json.dumps(out, indent=1, default=str))

# backends dir
bd = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\numerical\backends'
print('BACKENDS:', sorted(os.listdir(bd)))

# mip solver registry
p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\numerical\mip.py'
t = open(p, encoding='utf-8').read()
import re
m = re.search(r'solvers\s*=\s*\{.*?\}', t, re.S)
print('MIP solvers dict:', (m.group(0)[:800] if m else 'not found'))
for kw in ['cplex','gurobi','coin','CBC','COIN']:
    print(kw, '->', kw in t)

# binaries
for exe in ['ecl.exe','gcc.exe','g++.exe','7z.exe','bash.exe','make.exe','ninja.exe']:
    found = []
    for d in [os.path.join(env,'Library','bin'), os.path.join(env,'Library','mingw-w64','bin'),
              os.path.join(env,'Library','usr','bin'), os.path.join(env,'Scripts'), env]:
        p2 = os.path.join(d, exe)
        if os.path.isfile(p2): found.append(p2)
    print(exe, '->', found)

# openblas / lapack dlls
lib = os.path.join(env,'Library','lib')
for pat in ['*blas*','*lapack*']:
    print(pat, [os.path.basename(x) for x in glob.glob(os.path.join(lib,pat))][:8])

# dot sage
ds = out.get('DOT_SAGE')
if ds and os.path.isdir(ds):
    print('DOT_SAGE contents:', os.listdir(ds)[:20])
