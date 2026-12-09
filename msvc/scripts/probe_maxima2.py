import urllib.request, re
body = urllib.request.urlopen("https://mirrors.mit.edu/sage/spkg/upstream/maxima/", timeout=30).read().decode("utf-8", "replace")
files = sorted(set(re.findall(r'href="([^"]+\.(?:tar\.gz|tar\.bz2|tar\.xz|spkg|zip))"', body)))
for f in files[-8:]:
    print(f)
