import glob, os, subprocess, re, json
db = r"C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Tools\MSVC\14.29.30133\bin\Hostx64\x64\dumpbin.exe"
build = r"D:\sn\sage-10.10\build\cp312"
pyds = glob.glob(os.path.join(build, "**", "*.pyd"), recursive=True)
print("pyd count:", len(pyds), flush=True)
bad = []
deps = {}
for i, p in enumerate(pyds):
    try:
        out = subprocess.run([db, "/nologo", "/dependents", p], capture_output=True, text=True, timeout=120).stdout
    except Exception as e:
        bad.append((p, "dumpbin-error " + str(e)))
        continue
    dlls = re.findall(r"^\s+([A-Za-z0-9_.+-]+\.dll)\s*$", out, re.M)
    for d in dlls:
        deps.setdefault(d.lower(), 0)
        deps[d.lower()] += 1
    cyg = [d for d in dlls if "cyg" in d.lower() or d.lower().startswith("msys")]
    if cyg:
        bad.append((p, "cygwin/msys deps: " + ",".join(cyg)))
print("pyds with cygwin/msys deps:", len(bad), flush=True)
for b in bad[:30]:
    print("  ", os.path.relpath(b[0], build), "->", b[1], flush=True)
print("distinct DLL dependencies:", len(deps), flush=True)
for d, n in sorted(deps.items(), key=lambda kv: -kv[1])[:25]:
    print("  %-40s %d" % (d, n), flush=True)
json.dump({"bad": bad, "deps": deps}, open(r"D:\sn\singular-port\cygwin_scan.json", "w"), indent=1)
print("DONE", flush=True)
