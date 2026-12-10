
import subprocess, sys, os, json, concurrent.futures
root = r'D:\Users\liyi\Documents\deepseek-harness\sagemath'
env = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
sing = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular'
data = json.load(open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\rebuild_sources.json'))
common = ['/c','/MD','/O1','/std:c++14','-msse2','-fno-delete-null-pointer-checks','/W0','/FI','compat.h','/FI','intrin.h','/FI','string.h','/DSING_NDEBUG','/DOM_NDEBUG']
envinc = [env + r'\Library\include', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim']
lpinc = [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys', sing + r'\libpolys', sing + r'\libpolys\polys', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include'] + envinc
kinc = [sing, sing + r'\libpolys', sing + r'\libpolys\polys', sing + r'\kernel', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include'] + envinc
tasks = []
for item in data['lp']:
    tasks.append(('lp', item['key'], item['file'], lpinc, ['/DSINGULAR','/DDISABLE_GMP_CPP','/DNOSTREAMIO','/DHAVE_VSNPRINTF','/DHAVE_RINGS','/DHAVE_PLURAL','/DHAVE_SHIFTBBA','/DHAVE_NTL','/DHAVE_FLINT','/DHAVE_STRING_H','/DHAVE_STDLIB_H']))
for item in data['k']:
    tasks.append(('k', item['key'], item['file'], kinc, ['/DHAVE_RINGS','/DHAVE_PLURAL','/DHAVE_SHIFTBBA']))
def one(t):
    kind, key, src, incs, defs = t
    outdir = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild\obj' if kind=='lp' else r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel_rebuild\obj'
    os.makedirs(outdir, exist_ok=True)
    obj = os.path.join(outdir, key + '.obj')
    incargs = []
    for inc in incs: incargs += ['/I', inc]
    cmd = [r'clang-cl.exe'] + common + defs + incargs + [src, '/Fo' + obj]
    if src.endswith('.c'): cmd.insert(1, '/TC')
    p = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
    return kind, key, p.returncode, (p.stderr or '')[-500:]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
    res = list(ex.map(one, tasks))
for kind in ('lp','k'):
    sub = [r for r in res if r[0]==kind]
    bad = [r for r in sub if r[2]!=0]
    print(kind, 'total', len(sub), 'failed', len(bad), flush=True)
    for b in bad[:12]:
        print('FAIL', kind, b[1], b[2], b[3].replace('\n',' | ')[:300], flush=True)
