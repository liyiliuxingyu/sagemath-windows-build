#!/usr/bin/env python3
"""Install Singular factory GF addition tables (gftables) for the native-Windows port.

The factory GF(2^n) addition tables live in the Singular source tree under
subprojects/singular/factory/gftables but are not installed by the meson build.
factory aborts (0xC0000409) when it cannot open them, so this script copies
them into the locations searched by set_gftable_dir()/SAGE_LOCAL.

Usage: python install_gftables.py [--sage-root DIR]
"""
import argparse
import os
import shutil
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sage-root", default=os.environ.get("SAGE_ROOT", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"))
    ap.add_argument("--port-root", default=os.path.dirname(os.path.abspath(__file__)))
    args = ap.parse_args()

    src = os.path.join(args.sage_root, "subprojects", "singular", "factory", "gftables")
    if not os.path.isdir(src):
        print("ERROR: gftables source dir not found:", src)
        return 1
    tables = [f for f in os.listdir(src) if os.path.isfile(os.path.join(src, f))]
    if not tables:
        print("ERROR: no table files in", src)
        return 1
    print("source tables:", len(tables))

    try:
        from sage.env import SAGE_LOCAL
    except Exception:
        SAGE_LOCAL = os.environ.get("SAGE_LOCAL")
    dests = []
    if SAGE_LOCAL:
        dests.append(os.path.join(SAGE_LOCAL, "share", "singular", "gftables"))
    dests.append(os.path.join(args.port_root, "install", "share", "singular", "gftables"))

    for dst in dests:
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        n = len(os.listdir(dst))
        print("installed %d tables -> %s" % (n, dst))

    # sanity check: the tables used by GF(2^6) (q=64) must exist
    ok = all(os.path.exists(os.path.join(d, "64")) for d in dests)
    print("gftables installation:", "OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
