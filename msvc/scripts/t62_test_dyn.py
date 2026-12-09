import os, sys
from sage.libs.gap.libgap import libgap
p = "D:/sn/winports/gap-msvc/hello_win.dll"
print("file exists:", os.path.exists(p), flush=True)
try:
    print("loadable:", libgap.eval('IsDynamicModuleLoadable("%s")' % p), flush=True)
except Exception as e:
    print("loadable ERR:", type(e).__name__, str(e)[:200], flush=True)
try:
    print("load:", libgap.eval('LoadDynamicModule("%s")' % p), flush=True)
except Exception as e:
    print("load ERR:", type(e).__name__, str(e)[:300], flush=True)
try:
    print("call:", libgap.eval('HELLO_WORLD()'), flush=True)
except Exception as e:
    print("call ERR:", type(e).__name__, str(e)[:300], flush=True)
print("DONE", flush=True)
