import os, re, sys, subprocess, glob, time
from concurrent.futures import ThreadPoolExecutor, as_completed
WS = r'D:/Users/liyi/Documents/deepseek-harness/sagemath'
MINGW = WS + '/mingw'
BUILD = MINGW + '/src/sage-11.0.rc0/build/sage-distro'
VER = sys.argv[1]           # e.g. 312
OUTDIR = sys.argv[2]        # e.g. py312_build
PYDIRN = sys.argv[3]        # e.g. py312
TAG = sys.argv[4]           # e.g. cp312-win_amd64
OUT = MINGW + '/' + OUTDIR
PYDIR = MINGW + '/' + PYDIRN
PYVER = VER[0] + '.' + VER[1:]
PYINC = PYDIR + '/include/python' + PYVER
PYLIB = PYDIR + '/lib/libpython' + PYVER + '.dll.a'
PYNUMPY = PYDIR + '/lib/python' + PYVER + '/site-packages/numpy/_core/include'
PATH = MINGW + '/prefix/bin;' + PYDIR + '/bin;' + MINGW + '/msys64/ucrt64/bin;' + MINGW + '/msys64/usr/bin;' + os.environ.get('PATH','')
ENV = dict(os.environ); ENV['PATH'] = PATH
def sh(cmd, cwd=BUILD):
    r = subprocess.run(cmd, cwd=cwd, env=ENV, shell=True, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f'CMD FAILED ({r.returncode}): {cmd[:250]}\n{r.stderr[-1800:]}')
    return r
def parse_cmd(cmd, cwd=BUILD):
    r = subprocess.run(cmd, cwd=cwd, env=ENV, shell=True, capture_output=True, text=True)
    return [l.strip() for l in r.stdout.splitlines() if l.strip()]
def build_target(target):
    lines = parse_cmd(f'ninja -t commands {target}')
    compiles=[]; links=[]; rsp_links=[]
    for l in lines:
        if l.startswith('"cython"') or l.startswith('cython '): continue
        if '"-c"' in l or ' -c ' in l: compiles.append(l)
        elif '"-shared"' in l or ' -shared ' in l or ('@' in l and '.rsp' in l):
            if '.rsp' in l: rsp_links.append(l)
            else: links.append(l)
    if not compiles: raise RuntimeError(f'no compiles for {target}')
    # compile all sources
    for l in ([] if os.environ.get('SKIP_COMPILE') else compiles):
        l2 = l
        l2 = l2.replace(MINGW+'/msys64/ucrt64/include/python3.14', PYINC)
        l2 = l2.replace(MINGW+'/prefix/lib/python3.14/site-packages/numpy/_core/include', PYNUMPY)
        l2 = l2.replace('"-I', '"-I' + PYNUMPY + '" "-I', 1)
        objm = re.search(r'"-o"\s+(\S+)', l2) or re.search(r'-o\s+(\S+)', l2)
        if not objm: raise RuntimeError('no -o in compile '+l2[:200])
        obj = objm.group(1).strip('"')
        outobj = OUT + '/' + obj
        os.makedirs(os.path.dirname(outobj), exist_ok=True)
        l2 = l2.replace(obj, outobj)
        sh(l2)
    out_pyd = OUT + '/' + target.replace('.cp314-mingw_x86_64_ucrt_gnu.pyd', '.' + TAG + '.pyd')
    os.makedirs(os.path.dirname(out_pyd), exist_ok=True)
    for l in links:
        l2 = l.replace(MINGW+'/msys64/ucrt64/lib/libpython3.14.dll.a', PYLIB)
        l2 = l2.replace(MINGW+'/msys64/ucrt64/include/python3.14', PYINC)
        outm = re.search(r'"-o"\s+(\S+)', l2) or re.search(r'-o\s+(\S+)', l2)
        if not outm: raise RuntimeError('no -o in link '+l2[:200])
        out = outm.group(1).strip('"')
        # redirect all object inputs to OUT first
        l2 = re.sub(r'(?<![\w/])(src/sage/[^\s"]+\.obj)', lambda m: OUT + '/' + m.group(1), l2)
        # redirect only the -o output argument
        l2 = l2.replace('-o ' + out, '-o ' + out_pyd)
        l2 = l2.replace('"-o" "' + out + '"', '"-o" "' + out_pyd + '"')
        l2 = re.sub(r'"-Wl,--out-implib=[^"]*"', '', l2)
        sh(l2)
    for l in rsp_links:
        bn = open(BUILD+'/build.ninja', encoding='utf-8', errors='replace').read().splitlines()
        ei = next(i for i,x in enumerate(bn) if x.startswith('build '+target+':'))
        edge = bn[ei]; la = bn[ei+1].strip()
        if not la.startswith('LINK_ARGS = '): raise RuntimeError('no LINK_ARGS for '+target)
        linkargs = la[len('LINK_ARGS = '):]
        objs = [tok for tok in edge.split() if tok.endswith('.obj')]
        for o in objs:
            if not os.path.exists(OUT+'/'+o): raise RuntimeError('missing obj '+o)
        la2 = linkargs.replace(MINGW+'/msys64/ucrt64/lib/libpython3.14.dll.a', PYLIB)
        la2 = re.sub(r'"-Wl,--out-implib=[^"]*"', '', la2)
        rsp = OUT + '/' + os.path.basename(target).replace('.cp314-mingw_x86_64_ucrt_gnu.pyd', '_' + VER + '.rsp')
        open(rsp, 'w').write('"-o" "' + out_pyd + '" ' + ' '.join('"' + OUT + '/' + o + '"' for o in objs) + ' ' + la2)
        sh('"x86_64-w64-mingw32-g++" @' + rsp)
    return out_pyd
def main():
    site = MINGW + '/prefix/lib/python3.14/site-packages/sage'
    targets=[]
    for p in glob.glob(site + '/**/*.cp314-mingw_x86_64_ucrt_gnu.pyd', recursive=True):
        rel = os.path.relpath(p, MINGW + '/prefix/lib/python3.14/site-packages').replace(os.sep,'/')
        targets.append('src/' + rel)
    targets = sorted(set(targets))
    # SKIP_EXISTING: resume incremental builds
    _out = OUT + '/'
    targets = [x for x in targets if not (os.path.exists(_out + x.replace('.cp314-mingw_x86_64_ucrt_gnu.pyd', '.' + TAG + '.pyd')) and os.path.getsize(_out + x.replace('.cp314-mingw_x86_64_ucrt_gnu.pyd', '.' + TAG + '.pyd')) > 10000)]
    print('TARGETS', len(targets), 'VER', VER, flush=True)
    if len(sys.argv) > 5:
        print('SINGLE', build_target(sys.argv[5]), flush=True)
        return
    fails=[]; oks=0
    def run(t):
        try: build_target(t); return (t, None)
        except Exception as e: return (t, str(e)[-1000:])
    with ThreadPoolExecutor(max_workers=int(os.environ.get('BUILD_JOBS','8'))) as ex:
        futs={ex.submit(run,t):t for t in targets}
        done=0
        for f in as_completed(futs):
            t,err=f.result(); done+=1
            if err: fails.append((t,err)); print('FAIL', t, err[:250].replace('\n',' '), flush=True)
            else: oks+=1
            if done%20==0: print('PROGRESS', done, 'ok', oks, 'fail', len(fails), flush=True)
    open(MINGW+'/build_' + VER + '_fails.txt','w').write('\n'.join(t+'\n'+e+'\n' for t,e in fails))
    print('DONE ok', oks, 'fail', len(fails), flush=True)
if __name__ == '__main__': main()
