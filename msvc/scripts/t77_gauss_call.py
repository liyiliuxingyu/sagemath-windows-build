from sage.libs.gap.libgap import libgap
print("load:", libgap.eval('LoadPackage("gauss")'), flush=True)
r = libgap.eval('SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS([1,3,5],[3,4])')
print("result:", r, flush=True)
print("is list:", libgap.eval('IsList(SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS([1,3,5],[3,4]))'), flush=True)
print("DONE", flush=True)
