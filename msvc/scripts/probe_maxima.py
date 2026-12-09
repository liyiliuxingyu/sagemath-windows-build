import urllib.request, re
url = "https://mirrors.mit.edu/sage/spkg/upstream/maxima/"
try:
    body = urllib.request.urlopen(url, timeout=30).read().decode("utf-8", "replace")
    files = re.findall(r'href="([^"]+\.(?:tar\.gz|tar\.bz2|tar\.xz|spkg|zip))"', body)
    print("maxima mirror files:", sorted(set(files))[:10])
except Exception as e:
    print("FAIL:", e)
