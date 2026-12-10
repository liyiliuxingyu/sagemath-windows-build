
import zipfile, os, shutil
whl = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\mathjax_dl\sphinx_mathjax_offline-0.0.2-py3-none-any.whl'
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
dest = os.path.join(envroot, 'share', 'mathjax')
os.makedirs(dest, exist_ok=True)
z = zipfile.ZipFile(whl)
prefix = 'sphinx-mathjax-offline/static/mathjax/'
count = 0
fonts = 0
for n in z.namelist():
    if not n.startswith(prefix) or n.endswith('/'):
        continue
    rel = n[len(prefix):]
    out = os.path.join(dest, rel.replace('/', os.sep))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with z.open(n) as src, open(out, 'wb') as dst:
        shutil.copyfileobj(src, dst)
    count += 1
    if rel.endswith(('.woff', '.woff2', '.ttf')):
        fonts += 1
print('installed files:', count, 'fonts:', fonts)
print('tex-chtml.js exists:', os.path.exists(os.path.join(dest, 'tex-chtml.js')))
print('dest:', dest)
for root, dirs, files in os.walk(dest):
    depth = root[len(dest):].count(os.sep)
    if depth <= 1:
        print(' ', root[len(dest):] or '.', 'dirs=%d files=%d' % (len(dirs), len(files)))
