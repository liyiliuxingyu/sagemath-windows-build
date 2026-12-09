
import json, urllib.request, re
url = 'https://conda.anaconda.org/conda-forge/win-64/current_repodata.json'
print('downloading', url)
data = urllib.request.urlopen(url, timeout=120).read()
print('bytes:', len(data))
rep = json.loads(data)
pkgs = {}
for section in ('packages', 'packages.conda'):
    for fn, meta in rep.get(section, {}).items():
        pkgs[fn] = meta
print('packages:', len(pkgs))
names = sorted({meta['name'] for meta in pkgs.values()})
interesting = [n for n in names if re.search(r'graphviz|mathjax|pthread|texlive|latex', n, re.I)]
for n in interesting:
    versions = sorted({pkgs[fn]['version'] for fn in pkgs if pkgs[fn]['name']==n})
    print(n, versions[-5:])
