
"""Generic conda-forge win-64 package fetcher/extractor (no conda install).

Downloads the current repodata, resolves the runtime dependency closure of the
requested packages and unpacks them into a standalone directory (Library/...
layout preserved).  Intended for portable tools such as graphviz.
"""
import json
import os
import sys
import tarfile
import time
import urllib.request
import zipfile

import zstandard

CHANNEL = 'https://conda.anaconda.org/conda-forge/win-64/'
REPODATA = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json'
DLDIR = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_pkgs'

SKIP_DEPS = {'python', 'python_abi', 'pypy', 'pip', 'setuptools', 'wheel',
             '__win', '__unix', '__linux', '__osx', '__archspec'}


def load_repodata():
    if os.path.exists(REPODATA) and os.path.getsize(REPODATA) > 1_000_000:
        with open(REPODATA, encoding='utf-8') as f:
            return json.load(f)
    print('downloading repodata ...', flush=True)
    data = urllib.request.urlopen(CHANNEL + 'current_repodata.json', timeout=300).read()
    os.makedirs(os.path.dirname(REPODATA), exist_ok=True)
    with open(REPODATA, 'wb') as f:
        f.write(data)
    return json.loads(data)


def build_index(rep):
    idx = {}
    for section in ('packages', 'packages.conda'):
        for fn, meta in rep.get(section, {}).items():
            idx.setdefault(meta['name'], []).append((fn, meta))
    return idx


def pick(idx, name, spec=None):
    cands = idx.get(name)
    if not cands:
        return None
    def key(item):
        fn, meta = item
        ver = meta['version']
        parts = []
        for p in ver.replace('-', '.').split('.'):
            try:
                parts.append(int(p))
            except ValueError:
                parts.append(0)
        return (parts, meta.get('build_number', 0), fn.endswith('.conda'))
    cands = sorted(cands, key=key)
    return cands[-1]


def resolve(idx, roots):
    todo = list(roots)
    chosen = {}
    while todo:
        name = todo.pop()
        if name in chosen or name in SKIP_DEPS:
            continue
        item = pick(idx, name)
        if item is None:
            print('WARNING: package not found:', name)
            continue
        fn, meta = item
        chosen[name] = (fn, meta)
        for dep in meta.get('depends', []):
            depname = dep.split()[0].split('>=')[0].split('=')[0].strip()
            if depname.startswith('__'):
                continue
            if depname not in chosen and depname not in SKIP_DEPS:
                todo.append(depname)
    return chosen


def download(fn):
    os.makedirs(DLDIR, exist_ok=True)
    out = os.path.join(DLDIR, fn)
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return out
    url = CHANNEL + fn
    print('download', fn, flush=True)
    urllib.request.urlretrieve(url, out)
    return out


def extract_conda(path, dest):
    if not path.endswith('.conda'):
        # legacy .tar.bz2 package
        with tarfile.open(path, mode='r:*') as tar:
            tar.extractall(dest)
        return [path]
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        tars = [n for n in names if n.endswith('.tar.zst')]
        for n in tars:
            if n.startswith('info-'):
                continue
            with z.open(n) as f:
                dctx = zstandard.ZstdDecompressor()
                with dctx.stream_reader(f) as reader:
                    with tarfile.open(fileobj=reader, mode='r|') as tar:
                        tar.extractall(dest)
    return tars


def main():
    dest = sys.argv[1]
    roots = sys.argv[2:]
    os.makedirs(dest, exist_ok=True)
    rep = load_repodata()
    idx = build_index(rep)
    chosen = resolve(idx, roots)
    print('packages to fetch: %d' % len(chosen))
    for name in sorted(chosen):
        print('  %-32s %-20s %s' % (name, chosen[name][1]['version'], chosen[name][0]))
    for name in sorted(chosen):
        fn = chosen[name][0]
        path = download(fn)
        extract_conda(path, dest)
        print('extracted', name)
    with open(os.path.join(dest, 'packages.txt'), 'w', encoding='utf-8') as f:
        for name in sorted(chosen):
            f.write('%s %s\n' % (name, chosen[name][1]['version']))
    print('DONE ->', dest)


if __name__ == '__main__':
    main()
