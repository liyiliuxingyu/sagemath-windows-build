p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\sage.gaprc"
import shutil, os
bak = p + ".orig"
if not os.path.exists(bak):
    shutil.copy(p, bak)
t = open(p, encoding="utf-8").read()
old = """for p in _autoloads do
  LoadPackage(p);
od;"""
new = """# [native-Windows port] Some of these packages are present in the GAP
# installation but contain kernel modules (C/C++ shared libraries) that cannot
# be loaded by the native MSVC build of GAP (no dynamic loading).  Catch the
# resulting errors so that GAP library initialization still succeeds.
for p in _autoloads do
  CALL_WITH_CATCH( function() LoadPackage(p); end, [] );
od;"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("sage.gaprc patched")
else:
    print("pattern not found")
