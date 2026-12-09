"""Build a self-contained SageMath wheel for native Windows.

Bundles the staged Sage install tree, the conda environment's site-packages,
runtime DLLs, the share tree, and a sage_runtime.pth hook so that
import sage.all works from a plain Python installation.
"""
import base64
import hashlib
import os
import sys
import zipfile

STAGE = "D:/sn/wheel-stage"
SP = os.path.join(STAGE, "Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Lib/site-packages")
ENV = "D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev"
SHARE = os.path.join(ENV, "share")
LIB_SHARE = os.path.join(ENV, "Library", "share")
OUT = "D:/sn/wheel-out"
NAME = "sagemath"
VERSION = "10.10"
SKIP_SP = {"_sagemath_editable_loader.py", "sagemath-editable.pth", "__pycache__"}
SKIP_SUFFIX = (".dist-info", ".egg-info", ".egg-link")
SKIP_SP_PREFIX = ("sagemath",)

RUNTIME_PY = '''"""Runtime hook for the portable SageMath wheel."""
import os
import sys

try:
    _here = os.path.dirname(os.path.abspath(__file__))
    _rt = os.path.join(_here, "sage", "runtime")
    if os.path.isdir(_rt):
        _bin = os.path.join(_rt, "bin")
        if os.path.isdir(_bin):
            try:
                os.add_dll_directory(_bin)
            except (AttributeError, OSError):
                pass
            os.environ["PATH"] = _bin + os.pathsep + os.environ.get("PATH", "")
        os.environ.setdefault("SAGE_LOCAL", _rt)
        os.environ.setdefault("SAGE_SHARE", os.path.join(_rt, "share"))
        os.environ.setdefault("PYTHONUTF8", "1")
        _gap = os.path.join(_rt, "gap")
        _gapmsvc = os.path.join(_rt, "gap-msvc")
        if os.path.isdir(_gap):
            os.environ.setdefault("GAP_PREFIX", _gap)
        if os.path.isdir(_gapmsvc):
            os.environ.setdefault("GAP_RUNTIME_BIN", _gapmsvc)
            try:
                os.add_dll_directory(_gapmsvc)
            except (AttributeError, OSError):
                pass
            os.environ["PATH"] = _gapmsvc + os.pathsep + os.environ.get("PATH", "")
        for _d in (_gap, os.path.join(_gap, "bin")):
            if os.path.isdir(_d):
                try:
                    os.add_dll_directory(_d)
                except (AttributeError, OSError):
                    pass
        _singular = os.path.join(_bin, "Singular.exe")
        if os.path.exists(_singular):
            os.environ.setdefault("SINGULAR_BIN", _singular)
except Exception:
    pass
'''


def iter_files(root, prefix=""):
    for entry in os.scandir(root):
        rel = os.path.join(prefix, entry.name) if prefix else entry.name
        if entry.is_dir():
            yield from iter_files(entry.path, rel)
        else:
            yield entry.path, rel.replace(os.sep, "/")


def is_skipped_sp(name):
    if name in SKIP_SP:
        return True
    if name.lower().endswith(".pth"):
        return True
    return any(name.startswith(p) for p in SKIP_SP_PREFIX)


def add_bytes(zf, arcname, data, records):
    zf.writestr(arcname, data)
    digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()
    records.append("%s,sha256=%s,%d" % (arcname, digest, len(data)))


def add_file(zf, arcname, path, records):
    with open(path, "rb") as f:
        data = f.read()
    add_bytes(zf, arcname, data, records)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        OUT, "%s-%s-cp312-cp312-win_amd64.whl" % (NAME, VERSION))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = out + ".part"
    if os.path.exists(tmp):
        os.remove(tmp)
    records = []
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=3) as zf:
        for path, rel in iter_files(SP):
            add_file(zf, rel, path, records)
        sp_env = os.path.join(ENV, "Lib", "site-packages")
        for entry in os.scandir(sp_env):
            if is_skipped_sp(entry.name):
                continue
            if entry.is_dir():
                is_meta = entry.name.lower().endswith(SKIP_SUFFIX)
                for path, rel in iter_files(entry.path, entry.name):
                    parts = rel.split("/")
                    if "__pycache__" in parts:
                        continue
                    if is_meta:
                        rel = ".data/purelib/" + rel
                    add_file(zf, rel, path, records)
            else:
                add_file(zf, entry.name, entry.path, records)
        dll_dirs = [
            ENV,
            os.path.join(ENV, "Library", "bin"),
            os.path.join(ENV, "Library", "mingw-w64", "bin"),
            sp_env,
        ]
        seen = set()
        for d in dll_dirs:
            if not os.path.isdir(d):
                continue
            for entry in os.scandir(d):
                if not entry.is_file() or not entry.name.lower().endswith(".dll"):
                    continue
                key = entry.name.lower()
                if key in seen:
                    continue
                seen.add(key)
                add_file(zf, "sage/runtime/bin/" + entry.name, entry.path, records)
        for src, arcroot in [(SHARE, "sage/runtime/share"),
                             (LIB_SHARE, "sage/runtime/Library/share")]:
            if os.path.isdir(src):
                for path, rel in iter_files(src):
                    add_file(zf, arcroot + "/" + rel, path, records)
        gap_files = [
            ("lib", "lib"), ("grp", "grp"), ("bin", "bin"),
            ("etc", "etc"), ("gac", "gac"),
            ("gap.ini", "gap.ini"), ("sysinfo.gap", "sysinfo.gap"),
            ("gap.exe", "gap.exe"),
        ]
        gap_root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
        for src_rel, dst_rel in gap_files:
            src = os.path.join(gap_root, src_rel)
            if os.path.isdir(src):
                for path, rel in iter_files(src):
                    add_file(zf, "sage/runtime/gap/" + dst_rel + "/" + rel, path, records)
            elif os.path.isfile(src):
                add_file(zf, "sage/runtime/gap/" + dst_rel, src, records)
        gapmsvc_root = "D:/sn/winports/gap-msvc"
        for name in ["libgap.dll", "libgmp-10.dll", "zlib.dll", "gap.exe"]:
            src = os.path.join(gapmsvc_root, name)
            if os.path.isfile(src):
                add_file(zf, "sage/runtime/gap-msvc/" + name, src, records)
        add_bytes(zf, "sage_runtime.py", RUNTIME_PY.encode(), records)
        add_bytes(zf, "sage_runtime.pth", b"import sage_runtime\n", records)
        dist_info = "%s-%s.dist-info" % (NAME, VERSION)
        metadata = (
            "Metadata-Version: 2.1\n"
            "Name: %s\n"
            "Version: %s\n"
            "Requires-Python: >=3.12, <3.15\n"
            "Summary: SageMath 10.10 native Windows build (self-contained wheel)\n"
            % (NAME, VERSION))
        wheel = (
            "Wheel-Version: 1.0\n"
            "Generator: sage-windows-port\n"
            "Root-Is-Purelib: false\n"
            "Tag: cp312-cp312-win_amd64\n")
        add_bytes(zf, dist_info + "/METADATA", metadata.encode(), records)
        add_bytes(zf, dist_info + "/WHEEL", wheel.encode(), records)
        add_bytes(zf, dist_info + "/top_level.txt", b"sage\nsage_runtime\n", records)
        add_bytes(zf, dist_info + "/entry_points.txt", b"[console_scripts]\nsage = sage.cli:main\n", records)
        records.append(dist_info + "/RECORD,,")
        zf.writestr(dist_info + "/RECORD", "\n".join(records) + "\n")
    os.replace(tmp, out)
    print("wheel:", out)
    print("size MB:", round(os.path.getsize(out) / 1048576, 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
