import json, urllib.request
url = "https://api.anaconda.org/package/conda-forge/m4ri"
try:
    data = json.load(urllib.request.urlopen(url, timeout=30))
except Exception as e:
    print("ERR", e); raise SystemExit
files = data.get("files", [])
win = [f for f in files if f.get("attrs", {}).get("subdir") == "win-64"]
print("win-64 files:", len(win))
vers = sorted({f["version"] for f in win})
print("versions:", vers)
for f in sorted(win, key=lambda x: x["version"])[:12]:
    print(f["version"], f["basename"], f.get("size"))
