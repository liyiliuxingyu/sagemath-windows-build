
import re, urllib.request
html = urllib.request.urlopen('https://www.sagemath.org/mirrors.html', timeout=30).read().decode('utf-8', 'replace')
urls = sorted(set(re.findall(r'https?://[^"\'\s<>]+', html)))
hosts = sorted({re.sub(r'^(https?://[^/]+).*', r'\1', u) for u in urls if 'sagemath' in u or 'sage/' in u or 'Sage' in u})
print('total urls:', len(urls))
for u in urls:
    if any(k in u for k in ('sage', 'Sage')) and 'sagemath.org' not in u:
        print(u)
