import zipfile, hashlib, os
WS = r"D:\Users\liyi\Documents\deepseek-harness\sagemath"
src = os.path.join(WS, r"msvc\dist\release-all-numpy255\sagemath-10.10-cp315-cp315-win_amd64.whl")
outdir = os.path.join(WS, "_puremsvc")
os.makedirs(outdir, exist_ok=True)
dst = os.path.join(outdir, "sagemath-10.10-1-cp315-cp315-win_amd64.whl")  # PEP 427 build tag "1"
REC = "sagemath-10.10.dist-info/RECORD"

z = zipfile.ZipFile(src)
rec = z.read(REC).decode("utf-8")
init = z.read("sage/__init__.py").decode("utf-8")
OLD = '_gap_exe = _os.path.join(_bin, "gap.exe")'
NEW = ('_gap_exe = _os.path.join(_rt, "gap-msvc", "gap.exe")\n'
       '        _gmsvc = _os.path.join(_rt, "gap-msvc")\n'
       '        if _os.path.isdir(_gmsvc):\n'
       '            try: _os.add_dll_directory(_gmsvc)\n'
       '            except OSError: pass')
assert OLD in init, "anchor not found"
init2 = init.replace(OLD, NEW).replace("bundled MinGW GAP and native DLLs", "bundled MSVC GAP (gap-msvc) and native DLLs")
newdata = init2.encode("utf-8")
h = hashlib.sha256(newdata).hexdigest()
# update RECORD line for sage/__init__.py
oldline = None
lines = rec.splitlines()
for i,l in enumerate(lines):
    if l.startswith("sage/__init__.py,"):
        oldline = l; break
if oldline is None:
    # RECORD could be quoted; fall back to csv parse
    import csv
    for i,l in enumerate(lines):
        row = next(csv.reader([l]))
        if row and row[0] == "sage/__init__.py": oldline = l; break
assert oldline, "record line not found"
lines[i] = "sage/__init__.py,sha256=%s,%d" % (h, len(newdata))
rec2 = "\n".join(lines) + ("\n" if rec.endswith("\n") else "")

print("rewriting...")
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zo:
    for j, info in enumerate(z.infolist(), 1):
        if info.filename == "sage/__init__.py": data = newdata
        elif info.filename == REC: data = rec2.encode("utf-8")
        else: data = z.read(info.filename)
        zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.external_attr = info.external_attr
        zo.writestr(zi, data)
        if j % 10000 == 0: print(" ", j)
z.close()
print("wrote", dst, os.path.getsize(dst))
print("sha256", hashlib.sha256(open(dst,"rb").read()).hexdigest())
