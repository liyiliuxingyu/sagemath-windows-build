
import json, urllib.request
for name in ('mathjax', 'sphinx-mathjax-offline'):
    url = 'https://pypi.org/pypi/%s/json' % name
    try:
        data = json.loads(urllib.request.urlopen(url, timeout=30).read())
    except Exception as e:
        print(name, 'ERROR', e); continue
    info = data['info']
    print('===', name, info['version'], '|', info['summary'])
    print('requires:', info.get('requires_dist'))
    for f in data['urls']:
        print('  file:', f['filename'], f['size'])
