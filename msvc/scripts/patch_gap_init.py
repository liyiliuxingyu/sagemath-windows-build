p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\__init__.py"
t = open(p, encoding="utf-8").read()
if "add_dll_directory" not in t:
    t = '''import os
import sys

# [local native-Windows patch] add the GAP binary directories to the DLL
# search path; libgap.dll is MinGW-built and needs the MSYS2 runtime DLLs.
if sys.platform == "win32":
    for _env in ("GAP_PREFIX", "GAP_RUNTIME_BIN"):
        _d = os.environ.get(_env)
        if _d and os.path.isdir(_d):
            try:
                os.add_dll_directory(_d)
            except OSError:
                pass
    _bin = os.path.join(os.environ.get("GAP_PREFIX", ""), "bin")
    if os.path.isdir(_bin):
        try:
            os.add_dll_directory(_bin)
        except OSError:
            pass

''' + t
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("gap __init__.py patched")
else:
    print("already")
