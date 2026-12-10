
import subprocess, sys, os, json, concurrent.futures
root = r'D:\Users\liyi\Documents\deepseek-harness\sagemath'
env = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
sing = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular'
outdir = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\Singular\obj'
data = json.load(open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\singular_obj_sources.json'))
common = ['/c','/MD','/O1','/std:c++14','-msse2','-fno-delete-null-pointer-checks','/W0','/FI','compat.h','/FI','intrin.h','/FI','string.h','/DSING_NDEBUG','/OM_NDEBUG','/DLIBSINGULAR','/DHAVE_RINGS','/DHAVE_PLURAL','/DHAVE_SHIFTBBA']
incs = [sing, sing + r'\Singular', sing + r'\Singular\svd', sing + r'\kernel', sing + r'\libpolys', sing + r'\libpolys\polys', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim', env + r'\Library\include']
incargs = []
for i in incs: incargs += ['/I', i]
def one(item):
    key, src = item['key'], item['file']
    obj = os.path.join(outdir, key + '.obj')
    cmd = [r'clang-cl.exe'] + common + incargs + [src, '/Fo' + obj]
    if src.endswith('.c'): cmd.insert(1, '/TC')
    p = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
    return key, p.returncode, (p.stderr or '')[-400:]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
    res = list(ex.map(one, data))
bad = [r for r in res if r[1] != 0]
print('total', len(res), 'failed', len(bad), flush=True)
for k, rc, err in bad[:15]:
    print('FAIL', k, rc, err.replace('\n',' | ')[:300], flush=True)
