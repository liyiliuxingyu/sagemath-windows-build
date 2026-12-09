import urllib.request
base = "https://mirrors.mit.edu/sage/spkg/upstream/"
for d in ("sloane_database", "rubiks", "khoca", "kenzo", "graph_genus", "dot2tex", "phitigra", "database_cubic_hecke"):
    try:
        resp = urllib.request.urlopen(base + d + "/", timeout=20)
        body = resp.read().decode("utf-8", "replace")
        import re
        files = re.findall(r'href="([^"]+\.(?:tar\.gz|tar\.bz2|tar\.xz|spkg|zip))"', body)
        print(d, "->", sorted(set(files))[:6])
    except Exception as e:
        print(d, "-> FAIL", e)
