#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add missing pure-python packages (ipywidgets + deps) to a MSVC SageMath 10.10 wheel.

Sage's interactive terminal imports ipywidgets (sage.repl.display.formatter).
The cp313/cp314/cp315 MSVC 10.10 wheels were missing ipywidgets/comm/widgetsnbextension/
jupyterlab_widgets, so 'sage' crashed with: ModuleNotFoundError: No module named 'ipywidgets'.

This script copies entries from the given pkg wheels into the mega wheel:
  <pkg>/...                      -> <pkg>/...
  <pkg>-<ver>.dist-info/...      -> .data/purelib/<pkg>-<ver>.dist-info/...
and appends RECORD lines for them.
"""
import sys, os, zipfile, hashlib, csv, io, glob


def q(s):
    return '"' + s.replace('"', '""') + '"' if any(c in s for c in ',"\r\n') else s


def main(src, dst, pkg_dir):
    pkgs = sorted(glob.glob(os.path.join(pkg_dir, "*.whl")))
    z0 = zipfile.ZipFile(src)
    n0 = z0.namelist()
    n0set = set(n0)
    new_entries = []  # (name, data)
    for pw in pkgs:
        z = zipfile.ZipFile(pw)
        for info in z.infolist():
            name = info.filename
            top = name.split("/")[0]
            if top.endswith(".dist-info"):
                tgt = ".data/purelib/" + name
            else:
                tgt = name
            if tgt in n0set:
                raise SystemExit("conflict: %s already in wheel" % tgt)
            new_entries.append((tgt, z.read(name)))
        z.close()
    print("adding", len(new_entries), "files from", [os.path.basename(p) for p in pkgs])

    rec_name = "sagemath-10.10.dist-info/RECORD"
    rec = z0.read(rec_name).decode("utf-8")
    addlines = []
    for name, data in new_entries:
        addlines.append("%s,sha256=%s,%d" % (q(name), hashlib.sha256(data).hexdigest(), len(data)))
    # append (keep old lines as is)
    rec_new = rec
    if not rec_new.endswith("\n"):
        rec_new += "\n"
    rec_new += "\n".join(addlines) + "\n"

    total = len(n0)
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zo:
        for i, info in enumerate(z0.infolist(), 1):
            name = info.filename
            if name == rec_name:
                data = rec_new.encode("utf-8")
            else:
                data = z0.read(name)
            zi = zipfile.ZipInfo(name, date_time=info.date_time)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = info.external_attr
            zo.writestr(zi, data)
            if i % 10000 == 0:
                print("  %d / %d" % (i, total))
        for name, data in new_entries:
            zi = zipfile.ZipInfo(name)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zo.writestr(zi, data)
    z0.close()
    print("wrote", dst, os.path.getsize(dst))
    # verify
    z = zipfile.ZipFile(dst)
    nn = z.namelist()
    tops = sorted({x.split("/")[0] for x in nn if x.split("/")[0].endswith(".dist-info")})
    print("top-level dist-info:", tops)
    print("ipywidgets present:", any(x.startswith("ipywidgets/") for x in nn))
    print("sha256:", hashlib.sha256(open(dst, "rb").read()).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
