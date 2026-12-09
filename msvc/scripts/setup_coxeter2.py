import os
import re
import shutil

new_src = r"D:\sn\winports\pkgs\coxeter3\src2"
b = r"D:\sn\winports\build\coxeter3_new"
patchfile = r"D:\sn\sage-10.10\build\pkgs\coxeter3\patches\sage.patch"

if os.path.isdir(b):
    shutil.rmtree(b)
os.makedirs(b)
for name in os.listdir(new_src):
    s = os.path.join(new_src, name)
    d = os.path.join(b, name)
    if os.path.isdir(s):
        if name in ("trial",):
            continue
        shutil.copytree(s, d)
    else:
        shutil.copy2(s, d)
print("copied sources")

# extract new files from sage.patch (diff --git blocks starting with new file)
text = open(patchfile, encoding="latin-1").read().splitlines()
files = {}
cur = None
for line in text:
    m = re.match(r"^diff --git a/(\S+) b/(\S+)", line)
    if m:
        cur = m.group(2)
        files.setdefault(cur, [])
        continue
    if cur is None:
        continue
    if line.startswith("+++") or line.startswith("---") or line.startswith("@@"):
        continue
    if line.startswith("+"):
        files[cur].append(line[1:])
for name, lines in files.items():
    target = os.path.join(b, os.path.basename(name))
    if name.endswith((".cpp", ".h")) and lines:
        open(target, "w", encoding="latin-1", newline=chr(10)).write(chr(10).join(lines) + chr(10))
        print("created", target, len(lines), "lines")

# locations of remaining diffs
for name in files:
    print("patch file:", name)
