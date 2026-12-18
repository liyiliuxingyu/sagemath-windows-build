#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Fix SageMath 10.10 MSVC mega-wheel: 'multiple .dist-info directories found'.

pip 25+ rejects these wheels with:
  ERROR: sagemath has an invalid wheel, multiple .dist-info directories found:
         sagemath-10.10.dist-info, numpy-2.5.5.dist-info

This script moves the extra top-level *.dist-info directory (numpy-2.5.5.dist-info)
into the wheel's .data/purelib/ directory (where pip installs it into site-packages
anyway) and updates sagemath-10.10.dist-info/RECORD accordingly.

The repaired wheel keeps its ORIGINAL filename (PEP 427) and is written into a
sub-folder "fixed/" next to the input, e.g.
    C:\Users\liyi\Desktop\fixed\sagemath-10.10-cp314-cp314-win_amd64.whl
Do NOT rename it by appending "-fixed" - pip would reject that filename
("Invalid build number: cp314").

Usage:
    python fix_sagemath_wheel.py [path\to\sagemath-10.10-cpXXX-cpXXX-win_amd64.whl] [--no-install]

If no path is given, the script looks for a matching wheel in its own directory.
You can also drag & drop the .whl file onto fix_sagemath_wheel.bat.
"""
import glob
import hashlib
import os
import sys
import zipfile

# SHA-256 of the officially fixed wheels (release wheel-msvc-numpy255-2026-12-13 / wheel-multiabi-msvc-2026-12-12).
KNOWN_FIXED = {
    "sagemath-10.10-cp312-cp312-win_amd64.whl": "6fd49ce1ed7c4d5e3e729736094afecb7336af5336fdfc4237b6fc479829d68e",
    "sagemath-10.10-cp313-cp313-win_amd64.whl": "455530878b9f0f4b7d521af01946a0f4c27edb9f1ead51ca8ba19b9c3775ef2a",
    "sagemath-10.10-cp314-cp314-win_amd64.whl": "e8b8d994b0da1c3c4406bd89f9dd2aa94382543f62d83993993f19b2090c9353",
    "sagemath-10.10-cp315-cp315-win_amd64.whl": "03ba5b0d63ac69b1264b50eb5aa5eec17745897ad00b385b1fa9b0dfaf2b0a03",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def top_dist_infos(name_list):
    # first path component that looks like a .dist-info directory
    return sorted({n.split("/")[0] for n in name_list
                   if n.split("/")[0].endswith(".dist-info")})


def fix_wheel(src):
    """Return path of the fixed wheel (or src itself if already valid)."""
    src = os.path.abspath(src)
    if not os.path.exists(src):
        raise SystemExit("wheel not found: %s" % src)
    with zipfile.ZipFile(src) as z:
        names = z.namelist()
        top = top_dist_infos(names)
    print("top-level dist-info: %s" % top)
    extras = [d for d in top if not d.startswith("sagemath-")]
    if not extras:
        print("wheel is already valid (single dist-info) - no fix needed.")
        return src
    if not any(d.startswith("sagemath-") for d in top):
        raise SystemExit("not a sagemath wheel? (no sagemath-*.dist-info at top level)")
    print("extra top-level dist-info to move into .data/purelib/: %s" % extras)

    # Keep the wheel filename EXACTLY valid per PEP 427: write the repaired file
    # into "fixed/" with the same basename (no "-fixed" suffix in the name!).
    src_dir = os.path.dirname(src)
    fixed_dir = os.path.join(src_dir, "fixed")
    os.makedirs(fixed_dir, exist_ok=True)
    dst = os.path.join(fixed_dir, os.path.basename(src))
    total = len(names)
    print("rewriting %s -> %s ..." % (os.path.basename(src), dst))
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for i, info in enumerate(zin.infolist(), 1):
            name = info.filename
            data = zin.read(name)
            if any(name.startswith(d + "/") for d in extras):
                name = ".data/purelib/" + name
            elif name.endswith("/RECORD") and name.count("/") == 1 and name.startswith("sagemath-"):
                # update the big RECORD: paths of the moved files
                for d in extras:
                    data = data.replace((d + "/").encode("utf-8"),
                                        (".data/purelib/" + d + "/").encode("utf-8"))
            zi = zipfile.ZipInfo(name, date_time=info.date_time)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = info.external_attr
            zout.writestr(zi, data)
            if i % 10000 == 0:
                print("  %d / %d entries ..." % (i, total))
    # sanity check the result
    with zipfile.ZipFile(dst) as z:
        top2 = top_dist_infos(z.namelist())
        rec = None
        for n in z.namelist():
            if n.endswith(".dist-info/RECORD") and n.startswith("sagemath-"):
                rec = z.read(n).decode("utf-8", "replace")
        bad = 0
        if rec is not None:
            import csv
            zs = set(z.namelist())
            for line in rec.splitlines():
                row = next(csv.reader([line]))
                if len(row) >= 1 and row[0] not in zs and row[0] != "sagemath-10.10.dist-info/RECORD":
                    bad += 1
    print("fixed wheel: %s  (%d bytes)" % (dst, os.path.getsize(dst)))
    print("top-level dist-info now: %s" % top2)
    if len(top2) != 1:
        raise SystemExit("sanity check FAILED: still multiple dist-info: %s" % top2)
    if bad:
        print("info: %d RECORD entries did not match zip entries (old wheels may have this; pip still installs)" % bad)
    h = sha256_file(dst)
    print("sha256: %s" % h)
    exp = KNOWN_FIXED.get(os.path.basename(dst))
    if exp:
        print("MATCH: official fixed wheel hash!" if h == exp else
              "note: hash differs from the official fixed wheel (this is an older/newer build).")
    return dst


def main():
    args = [a for a in sys.argv[1:]]
    no_install = "--no-install" in args
    args = [a for a in args if not a.startswith("--")]
    if not args:
        here = os.path.dirname(os.path.abspath(__file__))
        cands = sorted(glob.glob(os.path.join(here, "sagemath-10.10-*.whl")))
        if not cands:
            print("no sagemath-10.10-*.whl found next to the script.")
            print(r"Usage: python fix_sagemath_wheel.py path\to\sagemath-10.10-cpXXX-cpXXX-win_amd64.whl")
            return 1
        if len(cands) > 1:
            print("found several wheels next to the script:")
            for c in cands:
                print("  " + c)
            print("drag the ONE wheel you want onto fix_sagemath_wheel.bat, or pass its path as argument.")
            return 1
        args = cands
    outputs = []
    for a in args:
        outputs.append(fix_wheel(a))
    if no_install:
        return 0
    for out in outputs:
        try:
            ans = input("\nInstall now with pip (--force-reinstall)? [Y/n]: ").strip().lower()
        except EOFError:
            ans = "n"
        if ans in ("", "y", "yes"):
            import subprocess
            rc = subprocess.call([sys.executable, "-m", "pip", "install", "--force-reinstall", out])
            print("pip exit code: %d" % rc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
