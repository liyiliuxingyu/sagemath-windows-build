from sage.libs.gap.libgap import libgap
print("load:", libgap.eval('LoadPackage("deepthought")'), flush=True)
try:
    r = libgap.eval('DTP_Binomial(10,3)')
    print("binomial:", r, flush=True)
    print("binomial2:", libgap.eval('DTP_Binomial(20,5)'), flush=True)
except Exception as e:
    print("call ERR", type(e).__name__, str(e)[:250], flush=True)
print("DONE", flush=True)
