import os, sys, zipfile, hashlib, base64, re
WS = r'D:/Users/liyi/Documents/deepseek-harness/sagemath'
MINGW = WS + '/mingw'
SITE = MINGW + '/prefix/lib/python3.14/site-packages'
DIST = 'sagemath-11.0rc0.dist-info'
SRC = SITE + '/sage'
BUILD = sys.argv[1]  # e.g. py315_build/src/sage
TAG = sys.argv[2]    # e.g. cp315-cp315-win_amd64
OUT = sys.argv[3]
PREFIX = sys.argv[4] if len(sys.argv)>4 else 'sage'
EXCL_EXT = ('.a','.pyx','.pxd','.pyc','.c','.cpp','.o','.pxi')
files = {}
def add_tree(root, relbase):
    for d, dirs, fs in os.walk(root):
        dirs[:] = [x for x in dirs if x != '__pycache__']
        for f in fs:
            p = os.path.join(d, f)
            if f.endswith(EXCL_EXT): continue
            if PREFIX == 'sage' and f.endswith('.pyd') and '.cp314-' in f: continue
            rel = os.path.join(relbase, os.path.relpath(p, root)).replace(os.sep, '/')
            files[rel] = p
add_tree(SRC, 'sage')
if os.path.isdir(BUILD):
    for d, dirs, fs in os.walk(BUILD):
        for f in fs:
            if f.endswith('.pyd'):
                p = os.path.join(d, f)
                if PREFIX == 'sage':
                    relbase = 'sage'
                    rel = os.path.join(relbase, os.path.relpath(p, BUILD)).replace(os.sep, '/')
                    files[rel] = p
                else:
                    rel = os.path.join(PREFIX, os.path.relpath(p, BUILD)).replace(os.sep, '/')
                    files[rel] = p
print('files', len(files), 'pyds', sum(1 for v in files.values() if v.endswith('.pyd')))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
def rec_line(name, data):
    h = hashlib.sha256(data).digest(); b = base64.urlsafe_b64encode(h).rstrip(b'=').decode()
    return f'{name},sha256={b},{len(data)}'
records = []
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for rel in sorted(files):
        p = files[rel]
        with open(p, 'rb') as f: data = f.read()
        z.writestr(rel, data)
        records.append(rec_line(rel, data))
    for f in ['METADATA','entry_points.txt']:
        p = SITE + '/' + DIST + '/' + f
        if os.path.exists(p):
            data = open(p, 'rb').read(); n = DIST + '/' + f; z.writestr(n, data); records.append(rec_line(n, data))
    lic = SITE + '/' + DIST + '/licenses'
    if os.path.isdir(lic):
        for f in os.listdir(lic):
            data = open(lic + '/' + f, 'rb').read(); n = DIST + '/licenses/' + f; z.writestr(n, data); records.append(rec_line(n, data))
    wheel = f'Wheel-Version: 1.0\nGenerator: sage-mingw-packager\nRoot-Is-Purelib: false\nTag: {TAG}\n'
    z.writestr(DIST + '/WHEEL', wheel); records.append(rec_line(DIST + '/WHEEL', wheel.encode()))
    tl = 'sage\n'; z.writestr(DIST + '/top_level.txt', tl); records.append(rec_line(DIST + '/top_level.txt', tl.encode()))
    rec = '\n'.join(records) + f'\n{DIST}/RECORD,,\n'
    z.writestr(DIST + '/RECORD', rec)
print('WROTE', OUT, os.path.getsize(OUT))
