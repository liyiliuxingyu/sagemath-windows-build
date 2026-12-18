import os, sys, zipfile, hashlib, base64, re, time
WS = r'D:/Users/liyi/Documents/deepseek-harness/sagemath'
MINGW = WS + '/mingw'
NO_GAP = os.environ.get('NO_GAP') == '1'
VER = sys.argv[1]
TAG = os.environ.get('MEGA_TAG', 'cp%s-cp%s-win_amd64' % (VER, VER))
OUT = sys.argv[2]
BUILD = os.environ.get('MEGA_BUILD', MINGW + '/py' + VER + '_build/src/sage')
SITE = os.environ.get('MEGA_SITE', MINGW + '/py' + VER + '/Lib/site-packages')
RUNTIME = MINGW + '/runtime_bundle'
PREFIX = MINGW + '/prefix/lib/python3.14/site-packages'
DIST = 'sagemath-11.0rc0.dist-info'
EXCL_DIRS = {'sage','sagemath-' + '11.0rc0.dist-info','pip','setuptools','wheel','pkg_resources','_distutils_hack','Cython','cython','meson','mesonpy','meson_python','pyproject_metadata','cython-3.3.2.dist-info','Cython-3.2.4.dist-info','meson-1.12.1.dist-info','meson_python-0.22.1.dist-info','pyproject_metadata-0.12.1.dist-info','__pycache__'}
files = {}
def add_file(arc, src, overwrite=True):
    if overwrite or arc not in files: files[arc] = src
def walk(root, arcbase, skip_ext=()):
    for d, dirs, fs in os.walk(root):
        dirs[:] = [x for x in dirs if x not in ('__pycache__',)]
        for f in fs:
            if f.endswith(skip_ext): continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root).replace(os.sep, '/')
            add_file(arcbase + '/' + rel, p)
# 1. sage base (.py and data) from prefix, skipping cp314 binaries and build artifacts
SOURCE_SAGE = PREFIX + '/sage'
for d, dirs, fs in os.walk(SOURCE_SAGE):
    dirs[:] = [x for x in dirs if x != '__pycache__']
    for f in fs:
        if f.endswith(('.a','.pyx','.pxd','.pyc','.c','.cpp','.o','.pxi')): continue
        if f.endswith('.pyd') and '.cp314-' in f: continue
        p = os.path.join(d, f); rel = os.path.relpath(p, SOURCE_SAGE).replace(os.sep, '/')
        add_file('sage/' + rel, p)
# 2. built pyds for VER
for d, dirs, fs in os.walk(BUILD):
    dirs[:] = [x for x in dirs if x != '__pycache__']
    for f in fs:
        if f.endswith('.pyd'):
            p = os.path.join(d, f); rel = os.path.relpath(p, BUILD).replace(os.sep, '/')
            add_file('sage/' + rel, p)
# 3. bundled runtime
for d, dirs, fs in os.walk(RUNTIME):
    dirs[:] = [x for x in dirs if x not in ('__pycache__',)]
    for f in fs:
        if f.endswith(('.pyc','.pdb')): continue
        p = os.path.join(d, f); rel = os.path.relpath(p, RUNTIME).replace(os.sep, '/')
        if rel.startswith('lib/python3.14'): continue
        if NO_GAP and (rel.startswith('share/gap/') or rel in ('bin/gap-msvc.exe','bin/gap-real.exe','bin/cygdb.exe')): continue
        add_file('sage/_runtime/' + rel, p)
# 4. third-party packages from alt Python site-packages
for name in sorted(os.listdir(SITE)):
    if name in EXCL_DIRS or name.startswith('sagemath') or name == 'sage': continue
    if name.endswith('.dist-info'):
        if name == 'sagemath-11.0rc0.dist-info': continue
        base = 'sage/_runtime_meta/' + name
        for d, dirs, fs in os.walk(os.path.join(SITE, name)):
            for f in fs:
                if f in ('RECORD',) or f.endswith('.pyc'): continue
                fp = os.path.join(d, f); rel = os.path.relpath(fp, SITE).replace(os.sep, '/')
                add_file('sage/_runtime_meta/' + rel, fp)
        continue
    if name.endswith('.egg-info'): continue
    p = os.path.join(SITE, name)
    if os.path.isdir(p):
        for d, dirs, fs in os.walk(p):
            dirs[:] = [x for x in dirs if x != '__pycache__']
            for f in fs:
                if f.endswith(('.pyc','.pdb')): continue
                fp = os.path.join(d, f); rel = os.path.relpath(fp, SITE).replace(os.sep, '/')
                add_file(rel, fp)
    else:
        if name.endswith('.pth') and 'distutils' in name: continue
        if name == 'sitecustomize.py': continue
        add_file(name, p)
print('FILES', len(files), 'pyds', sum(1 for k in files if k.endswith('.pyd')), 'NO_GAP', NO_GAP, flush=True)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
def rh(data):
    return 'sha256=' + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b'=').decode()
records=[]; t0=time.time(); n=0; total=0
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED, compresslevel=6, allowZip64=True) as z:
    for arc in sorted(files):
        src = files[arc]
        with open(src, 'rb') as f: data = f.read()
        z.writestr(arc, data); records.append(f'{arc},{rh(data)},{len(data)}'); n+=1; total+=len(data)
        if n % 5000 == 0: print('PROGRESS', n, 'rawMB', round(total/1e6,1), 'elapsed', round(time.time()-t0,1), flush=True)
    for f in ['METADATA','entry_points.txt']:
        p = PREFIX + '/' + DIST + '/' + f
        if os.path.exists(p):
            data = open(p,'rb').read()
            if f == 'METADATA':
                data = re.sub(rb'^Requires-Dist:.*\n', b'', data, flags=re.M)
                data = re.sub(rb'^Provides-Extra:.*\n', b'', data, flags=re.M)
                if VER == '312':
                    data = re.sub(rb'^Requires-Python: .*$', b'Requires-Python: >=3.12', data, flags=re.M)
            n_arc = DIST + '/' + f; z.writestr(n_arc, data); records.append(f'{n_arc},{rh(data)},{len(data)}')
    lic = PREFIX + '/' + DIST + '/licenses'
    if os.path.isdir(lic):
        for f in os.listdir(lic):
            data = open(lic+'/'+f,'rb').read(); n_arc = DIST + '/licenses/' + f; z.writestr(n_arc, data); records.append(f'{n_arc},{rh(data)},{len(data)}')
    wheel = f'Wheel-Version: 1.0\nGenerator: sage-mingw-mega-packager\nRoot-Is-Purelib: false\nTag: {TAG}\n'
    z.writestr(DIST + '/WHEEL', wheel); records.append(f'{DIST}/WHEEL,{rh(wheel.encode())},{len(wheel.encode())}')
    tl = 'sage\n'; z.writestr(DIST + '/top_level.txt', tl); records.append(f'{DIST}/top_level.txt,{rh(tl.encode())},{len(tl.encode())}')
    rec = '\n'.join(records) + f'\n{DIST}/RECORD,,\n'; z.writestr(DIST + '/RECORD', rec)
print('WROTE', OUT, os.path.getsize(OUT), 'elapsed', round(time.time()-t0,1), flush=True)
