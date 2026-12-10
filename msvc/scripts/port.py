#!/usr/bin/env python3
"""Standardized entry point for the native-Windows Sage port.

Usage (from an activated sage-dev environment):

    python port.py doctor          # environment / toolchain sanity (fast)
    python port.py verify --quick  # import Sage and check key features
    python port.py verify --full   # run run_final_verify.bat (longer)
    python port.py build           # incremental rebuild (run_fullbuild.bat)
    python port.py clean           # ninja clean of build/cp312 (no full wipe)
    python port.py docs --what html --name en/faq   # build one documentation manual
    python port.py pdf --name en/faq                # build one PDF manual

The script only orchestrates the existing .bat helpers in D:/sn/singular-port;
none of the conda-installed packages are touched.
"""
import argparse
import os
import subprocess
import sys

PORT_DIR = os.path.dirname(os.path.abspath(__file__))
SAGE_ROOT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"
BUILD_DIR = os.path.join(SAGE_ROOT, "build", "cp312")


def run(cmd, **kw):
    print("+", " ".join(cmd), flush=True)
    return subprocess.call(cmd, **kw)


def doctor(args):
    import shutil
    import tempfile
    checks = []
    py = sys.executable
    checks.append(("python", os.path.exists(py)))
    checks.append(("sage src", os.path.isdir(os.path.join(SAGE_ROOT, "src", "sage"))))
    checks.append(("build dir", os.path.isdir(BUILD_DIR)))
    checks.append(("cl (MSVC)", shutil.which("cl") is not None))
    checks.append(("ninja", shutil.which("ninja") is not None))
    checks.append(("meson", shutil.which("meson") is not None))
    ok = True
    for name, value in checks:
        print("  [%s] %s" % ("OK" if value else "MISSING", name))
        ok = ok and value
    for exe in ("ecm.exe", "dot.exe", "pdflatex.exe"):
        found = shutil.which(exe)
        print("  [%s] %s%s" % ("OK" if found else "MISSING", exe,
                               (" -> " + found) if found else ""))
    return 0 if ok else 1


def verify(args):
    if args.full:
        return run([os.path.join(PORT_DIR, "run_final_verify.bat")])
    code = ("from sage.all import *; from sage.version import version; "
            "print('Sage', version); "
            "from sage.features.libhomfly import Libhomfly; "
            "from sage.features.coxeter3 import Coxeter3; "
            "print('libhomfly:', Libhomfly().is_present().is_present); "
            "print('coxeter3:', Coxeter3().is_present().is_present)")
    return run([sys.executable, "-c", code])


def build(args):
    return run([os.path.join(PORT_DIR, "run_fullbuild.bat")])


def clean(args):
    ninja = os.path.join(os.environ.get("CONDA_PREFIX", ""), "Library", "bin", "ninja.exe")
    if not os.path.exists(ninja):
        ninja = "ninja"
    return run([ninja, "-C", BUILD_DIR, "clean"])


def docs(args):
    cmd = [os.path.join(PORT_DIR, "build_docs_batch.py"), args.what, args.name]
    return run([sys.executable] + cmd)


def pdf(args):
    return run([sys.executable, os.path.join(PORT_DIR, "build_docs_batch.py"),
                "pdf", args.name])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    d = sub.add_parser("doctor", help="check the toolchain")
    d.set_defaults(func=doctor)
    v = sub.add_parser("verify", help="verify the build")
    v.add_argument("--full", action="store_true", help="run the full verification")
    v.add_argument("--quick", action="store_true", help="quick import / feature check")
    v.set_defaults(func=verify)
    b = sub.add_parser("build", help="incremental rebuild")
    b.set_defaults(func=build)
    c = sub.add_parser("clean", help="ninja clean")
    c.set_defaults(func=clean)
    do = sub.add_parser("docs", help="build one HTML manual")
    do.add_argument("--what", default="html", choices=["html", "latex", "inventory"])
    do.add_argument("--name", default="en/faq")
    do.set_defaults(func=docs)
    pp = sub.add_parser("pdf", help="build one PDF manual")
    pp.add_argument("--name", default="en/faq")
    pp.set_defaults(func=pdf)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
