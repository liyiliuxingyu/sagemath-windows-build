
import subprocess, sys, os, json, concurrent.futures
root = r'D:\Users\liyi\Documents\deepseek-harness\sagemath'
env = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
srcdir = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\factory'
outdir = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\factory_build\obj'
os.makedirs(outdir, exist_ok=True)
incs = [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include\factory', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\factory', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim', env + r'\Library\include']
incargs = []
for i in incs: incargs += ['/I', i]
files = json.load(open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\factory_cc_list.json'))
skip = ('examples\\application.cc','examples\\factorize.cc','examples\\gcd.cc','gengftables-conway.cc','templates\\ftmpl_afactor.cc','templates\\ftmpl_array.cc','templates\\ftmpl_factor.cc','templates\\ftmpl_list.cc','templates\\ftmpl_matrix.cc','test.cc','test_install.cc')
files = [f for f in files if f not in skip]
def one(f):
    src = os.path.join(srcdir, f)
    obj = os.path.join(outdir, f.replace('\\','_').replace('.cc','.obj'))
    cmd = [r'clang-cl.exe', '/c', '/MD', '/O1', '/W0', '-Wno-c++11-narrowing', '/std:c++14', '/FI', 'compat.h', '/FI', 'intrin.h', '/DHAVE_NTL'] + incargs + [src, '/Fo' + obj]
    p = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
    return f, p.returncode, (p.stderr or '')[-400:]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
    results = list(ex.map(one, files))
bad = [r for r in results if r[1] != 0]
print('total', len(results), 'failed', len(bad), flush=True)
for f, rc, err in bad[:15]:
    print('FAIL', f, rc, err.replace('\n',' | ')[:250], flush=True)
