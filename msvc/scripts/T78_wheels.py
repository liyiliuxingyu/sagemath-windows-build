import json, urllib.request, ssl
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def get(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
        return json.loads(r.read().decode())
for pkg in ['regina','khoca','rpy2','rpy2-rinterface','rpy2-robjects','mathics3','mathics3-scanner','pystemmer']:
    try:
        d = get('https://pypi.org/pypi/%s/json' % pkg)
    except Exception as e:
        print(pkg, 'ERR', e); continue
    print('=====', pkg, 'latest', d['info']['version'])
    wins = []
    for ver, files in d['releases'].items():
        for f in files:
            fn = f['filename']
            if 'win_amd64' in fn and ('cp312' in fn or 'abi3' in fn):
                wins.append((ver, fn))
    wins.sort()
    print('  win_amd64 cp312/abi3 wheels:', len(wins))
    for w in wins[-8:]: print('   ', w[0], w[1])
