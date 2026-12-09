import faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
libgap.LoadPackage("Gauss")
def t(name, a, b):
    print("CASE:", name, flush=True)
    r = libgap.eval('SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS(%s,%s)' % (a,b))
    print("  ->", r, flush=True)
t("empty", "[]", "[]")
t("a_only", "[1]", "[]")
t("b_only", "[]", "[1]")
t("disjoint", "[1]", "[2]")
t("overlap", "[1,2]", "[2,3]")
print("DONE", flush=True)
