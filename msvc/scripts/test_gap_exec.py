from sage.all import libgap
print("libgap imported", flush=True)
try:
    r = libgap.eval('Exec("echo hello from the shell");')
    print("Exec result:", repr(str(r)), flush=True)
except BaseException as e:
    import traceback
    traceback.print_exc()
    print("Exec FAILED", type(e).__name__, flush=True)
try:
    r2 = libgap.eval('Exec("echo second");')
    print("Exec2 result:", repr(str(r2)), flush=True)
except BaseException as e:
    print("Exec2 FAILED", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
