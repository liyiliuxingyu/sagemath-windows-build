import json, re, sys, urllib.request, ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def get_json(url, timeout=25):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return r.status, json.loads(r.read().decode('utf-8', 'replace'))
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return 'ERR:%s' % type(e).__name__, None

pypi_names = ['ptyprocess','khoca','mathics','Mathics3','regina','rpy2','cplex','gurobipy',
              'jupymake','JuPyMake','brial','sage-numerical-backends-coin',
              'sage-numerical-backends-cplex','sage-numerical-backends-gurobi',
              'plantri','buckygen','benzene','csdp','flatter','fricas','giac','kenzo',
              'rubiks','octave','scilab','macaulay2','sloane','sloane-database',
              'rankwidth','cbclib','coinor-cbc']
conda_names = ['ptyprocess','khoca','mathics','regina','rpy2','cplex','gurobi','jupymake',
               'brial','plantri','buckygen','benzene','csdp','flatter','fricas','giac',
               'kenzo','rubiks','octave','scilab','macaulay2','sloane','rankwidth','rw',
               'cbc','coinmp','coin-or-cbc']

res = {'pypi': {}, 'conda': {}}

for n in pypi_names:
    code, d = get_json('https://pypi.org/pypi/%s/json' % n)
    if not d:
        res['pypi'][n] = {'status': code}
        continue
    info = d['info']
    ver = info['version']
    files = d['releases'].get(ver, [])
    names = [f['filename'] for f in files]
    win_cp312 = [x for x in names if 'win_amd64' in x and 'cp312' in x]
    win_any = [x for x in names if 'win_amd64' in x]
    anywhl = [x for x in names if x.endswith('.whl')]
    sdists = [x for x in names if x.endswith(('.tar.gz','.zip'))]
    res['pypi'][n] = {'status': code, 'version': ver, 'license': (info.get('license') or '')[:60],
                      'win_cp312': win_cp312[:4], 'win_any_count': len(win_any),
                      'win_any': win_any[:4], 'anywheel_count': len(anywhl),
                      'pure_any': [x for x in anywhl if 'py3-none-any' in x or 'py2.py3-none-any' in x][:3],
                      'sdist': sdists[:2], 'requires_python': info.get('requires_python')}

for n in conda_names:
    code, d = get_json('https://api.anaconda.org/package/conda-forge/%s' % n)
    if not d:
        res['conda'][n] = {'status': code}
        continue
    files = d.get('files', [])
    win = [f['basename'] for f in files if f.get('basename','').startswith('win-64/')]
    res['conda'][n] = {'status': code, 'latest_version': d.get('latest_version'),
                       'platforms': d.get('conda_platforms'), 'win_count': len(win),
                       'win_latest': win[-3:], 'license': (d.get('license') or '')[:60]}

with open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\T78_screen.json', 'w', encoding='utf-8') as fh:
    json.dump(res, fh, indent=1)

print('=== PyPI ===')
for n, r in res['pypi'].items():
    if 'version' not in r:
        print('%-34s %s' % (n, r['status']))
    else:
        print('%-34s v%-10s cp312win=%-2d winany=%-3d anywhl=%-3d pure=%-2d sdist=%d  %s' % (
            n, r['version'], len(r['win_cp312']), r['win_any_count'], r['anywheel_count'],
            len(r['pure_any']), len(r['sdist']), ','.join(r['win_cp312'] or r['pure_any'] or r['sdist'])[:70]))
print()
print('=== conda-forge ===')
for n, r in res['conda'].items():
    if 'latest_version' not in r:
        print('%-20s %s' % (n, r['status']))
    else:
        print('%-20s v%-12s platforms=%-30s win_count=%-3d %s' % (n, r['latest_version'], ','.join(r['platforms'] or [])[:30], r['win_count'], (r['win_latest'][-1] if r['win_latest'] else '')))
