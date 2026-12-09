
import re, urllib.request
html = urllib.request.urlopen('https://www.sagemath.org/mirrors.html', timeout=30).read().decode('utf-8', 'replace')
# find any href values
hrefs = re.findall(r'href=[\'"]([^\'"]+)[\'"]', html)
hosts = []
for h in hrefs:
    m = re.match(r'(?:https?:)?//([^/]+)/?', h)
    if m and 'sagemath.org' not in m.group(1):
        hosts.append(m.group(1))
print('unique hosts:', sorted(set(hosts)))
print('sample hrefs:', [h for h in hrefs if 'sage' in h.lower()][:30])
