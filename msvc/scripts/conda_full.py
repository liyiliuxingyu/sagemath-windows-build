
import json, urllib.request
print('fetching full repodata...')
url = 'https://conda.anaconda.org/conda-forge/win-64/repodata.json'
data = urllib.request.urlopen(url, timeout=300).read()
print('bytes:', len(data))
rep = json.loads(data)
pkgs = {}
for section in ('packages', 'packages.conda'):
    pkgs.update(rep.get(section, {}))
print('packages:', len(pkgs))
for n in ('mathjax', 'graphviz', 'pthreads-win32'):
    vers = sorted({m['version'] for m in pkgs.values() if m['name'] == n})
    print(n, vers)
