from sage.libs.gap.libgap import libgap
print("size:", libgap.eval('Size(SymmetricGroup(5))'), flush=True)
print("2+2:", libgap.eval('2+2'), flush=True)
print("SMOKE_OK", flush=True)
