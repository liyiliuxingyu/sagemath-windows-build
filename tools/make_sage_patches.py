"""Collect the native-Windows Sage source modifications as a patch set.

Compares the working Sage source tree against the pristine sagemath-10.10
sdist and writes:

  msvc/sage-patches/files/<path>        full modified files
  msvc/sage-patches/sagemath-10.10-native-windows.patch   unified diff
  msvc/sage-patches/FILES.md            list of modified files

Usage: python tools/make_sage_patches.py [ORIG_SRC] [CUR_SRC]
"""
import difflib
import hashlib
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_ORIG = r"D:\sn\singular-port\_docsrecon_tmp\sdist\sagemath-10.10\src"
DEFAULT_CUR = r"D:\sn\sage-10.10\src"

EXTS = {".py", ".pyx", ".pxd", ".pxi", ".pyi", ".h", ".c", ".cc", ".cpp",
        ".toml", ".cfg", ".in", ".txt"}
SKIP_DIRS = {"build", "__pycache__", "doc"}


def walk(root):
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for f in filenames:
            if os.path.splitext(f)[1].lower() in EXTS or f == "meson.build":
                rel = os.path.relpath(os.path.join(dirpath, f), root).replace(os.sep, "/")
                out.append(rel)
    return sorted(out)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    orig = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_ORIG
    cur = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_CUR
    outdir = os.path.join(REPO, "msvc", "sage-patches")
    filesdir = os.path.join(outdir, "files")
    os.makedirs(filesdir, exist_ok=True)

    patch_lines = []
    modified = []
    for rel in walk(cur):
        curp = os.path.join(cur, rel)
        origp = os.path.join(orig, rel)
        if not os.path.exists(origp):
            continue
        if sha(curp) == sha(origp):
            continue
        modified.append(rel)
        dst = os.path.join(filesdir, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(curp, "rb") as f:
            data = f.read()
        with open(dst, "wb") as f:
            f.write(data)
        with open(origp, encoding="utf-8", errors="replace") as f:
            a = f.readlines()
        with open(curp, encoding="utf-8", errors="replace") as f:
            b = f.readlines()
        diff = list(difflib.unified_diff(
            a, b,
            fromfile="a/" + rel, tofile="b/" + rel, n=3))
        patch_lines.extend(diff)

    patch_path = os.path.join(outdir, "sagemath-10.10-native-windows.patch")
    with open(patch_path, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(patch_lines)

    with open(os.path.join(outdir, "FILES.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Modified Sage 10.10 source files (native Windows port)\n\n")
        f.write("Base: official sagemath-10.10 source tree.\n")
        f.write("Full modified files are under the files/ directory; a unified diff is in\n")
        f.write("sagemath-10.10-native-windows.patch.\n\n")
        for rel in modified:
            f.write("- " + rel + "\n")

    print("modified files:", len(modified))
    print("patch size:", os.path.getsize(patch_path), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())