import os
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10"
files = [
 "src/sage/misc/cachefunc.pyx", "src/sage/misc/functional.py",
 "src/sage/misc/prandom.py", "src/sage/misc/randstate.pyx",
 "src/sage/misc/flatten.py", "src/sage/misc/misc.py",
 "src/sage/misc/sage_timeit.py", "src/sage/misc/lazy_attribute.pyx",
 "src/sage/misc/sage_ostools.py", "src/sage/rings/integer.pyx",
 "src/sage/rings/rational.pyx", "src/sage/rings/integer_ring.pyx",
 "src/sage/rings/rational_field.py",
 "src/sage/rings/finite_rings/integer_mod.pyx",
 "src/sage/rings/finite_rings/integer_mod_ring.py",
 "src/sage/matrix/matrix_space.py", "src/sage/matrix/matrix0.pyx",
 "src/sage/structure/element.pyx", "src/sage/structure/parent.pyx",
]
ok = []
for f in files:
    p = os.path.join(root, f.replace("/", os.sep))
    print("OK " if os.path.exists(p) else "MISSING ", f)
    if os.path.exists(p):
        ok.append(f)
print("usable:", len(ok))
print("LIST=" + " ".join(ok))
