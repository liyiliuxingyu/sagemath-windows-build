from sage.libs.gap.libgap import libgap
p = "D:/sn/winports/gap-msvc/hello_win.dll"
def ev(code):
    try:
        r = libgap.eval(code)
        print(code, "=>", repr(r), flush=True)
    except Exception as e:
        print(code, "ERR", type(e).__name__, str(e)[:250], flush=True)
ev('IsBound(HELLO_WORLD)')
ev('LoadDynamicModule("%s")' % p)
ev('IsBound(HELLO_WORLD)')
ev('Print(HELLO_WORLD())')
ev('HELLO_WORLD()')
# try package atlasrep (needs dynamic module?)
for pkg in ["atlasrep", "example"]:
    ev('LoadPackage("%s")' % pkg)
print("DONE", flush=True)
