import zipfile, hashlib, os, sys
src_wheel, out_wheel, prefix_dir, gap_root, gap_bin = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]

BOOT = """
# Wheel runtime bootstrap (bundled MinGW GAP and native DLLs).
import os as _os
def _bootstrap_wheel_runtime():
    try:
        _rt = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "runtime")
        if not _os.path.isdir(_rt):
            return
        _bin = _os.path.join(_rt, "bin")
        if _os.path.isdir(_bin):
            if hasattr(_os, "add_dll_directory"):
                try: _os.add_dll_directory(_bin)
                except OSError: pass
            if _bin not in _os.environ.get("PATH", ""):
                _os.environ["PATH"] = _bin + ";" + _os.environ.get("PATH", "")
        _gap = _os.path.join(_rt, "gap")
        _gap_exe = _os.path.join(_bin, "gap.exe")
        if _os.path.isdir(_gap) and _os.path.exists(_gap_exe):
            _os.environ.setdefault("GAP_ROOT_DIRECTORY", _gap)
            _os.environ.setdefault("SAGE_GAP_ROOT", _gap)
            _os.environ.setdefault("SAGE_GAP_COMMAND", '"' + _gap_exe + '" -A -l "' + _gap + '"')
    except Exception:
        pass
_bootstrap_wheel_runtime()
"""

EXTRA_BIN = ["gap.exe","gap-real.exe","libgap.dll","libgmp-10.dll","libwinpthread-1.dll","libgcc_s_seh-1.dll","libstdc++-6.dll","libreadline8.dll","libtermcap-0.dll","libz-1.dll"]

records = []  # (path, sha256hex, size)
def add(zf, name, data):
    zi = zipfile.ZipInfo(name)
    zi.compress_type = zipfile.ZIP_DEFLATED
    zi.external_attr = 0o644 << 16
    zf.writestr(zi, data)
    records.append((name, hashlib.sha256(data).hexdigest(), len(data)))

zin = zipfile.ZipFile(src_wheel)
zout = zipfile.ZipFile(out_wheel, "w", zipfile.ZIP_DEFLATED)

init_name = "sage/__init__.py"
for info in zin.infolist():
    name = info.filename
    if name.endswith("/"):
        continue
    if name.startswith("sage/runtime/gap/"):
        continue  # replaced by complete MinGW GAP tree
    if name == "sagemath-10.10.dist-info/RECORD":
        continue  # regenerated below
    data = zin.read(name)
    if name == init_name:
        data = (BOOT + "\n").encode("utf-8") + data
    add(zout, name, data)
zin.close()

# complete MinGW GAP tree
for root, dirs, files in os.walk(gap_root):
    for f in files:
        p = os.path.join(root, f)
        rel = os.path.relpath(p, gap_root).replace("\\", "/")
        with open(p, "rb") as fh:
            add(zout, "sage/runtime/gap/" + rel, fh.read())

# bundled GAP binaries and DLLs
for f in EXTRA_BIN:
    p = os.path.join(gap_bin, f)
    if os.path.exists(p):
        with open(p, "rb") as fh:
            add(zout, "sage/runtime/bin/" + f, fh.read())

# regenerate RECORD with CSV-quoted paths
def q(s):
    return '"' + s.replace('"', '""') + '"' if any(c in s for c in ',"\r\n') else s
lines = []
for name, h, size in records:
    lines.append("%s,sha256=%s,%d" % (q(name), h, size))
lines.append("%s,," % q("sagemath-10.10.dist-info/RECORD"))
add(zout, "sagemath-10.10.dist-info/RECORD", ("\n".join(lines) + "\n").encode("utf-8"))
zout.close()
print("WROTE", out_wheel, os.path.getsize(out_wheel))