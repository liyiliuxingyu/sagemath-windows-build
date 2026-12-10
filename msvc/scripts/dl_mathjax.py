
import json, urllib.request, os
os.makedirs(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\mathjax_dl', exist_ok=True)
url = 'https://pypi.org/pypi/sphinx-mathjax-offline/json'
data = json.loads(urllib.request.urlopen(url, timeout=30).read())
whl = [f for f in data['urls'] if f['filename'].endswith('.whl')][0]
print('downloading', whl['filename'], whl['size'])
out = os.path.join(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\mathjax_dl', whl['filename'])
urllib.request.urlretrieve(whl['url'], out)
print('saved', out, os.path.getsize(out))
# inspect wheel contents
import zipfile
z = zipfile.ZipFile(out)
names = z.namelist()
print('files:', len(names))
for n in names[:40]:
    print(' ', n)
# find version info
for n in names:
    if n.endswith('METADATA'):
        print(z.read(n).decode('utf-8', 'replace')[:800])
