import glob, os
b = r"D:\sn\sage-10.10\build\cp312"
for pat in ["**/padic_relaxed_element*.pyd", "**/integer_mod*.pyd"]:
    fs = glob.glob(os.path.join(b, pat), recursive=True)
    print(pat, "->", [os.path.relpath(f, b) for f in fs][:3], flush=True)
import sage.rings.padics.padic_relaxed_element as m
print("padic_relaxed_element import OK:", m.__name__, flush=True)
from sage.all import Zp
R = Zp(5, prec=10)
print("Zp import OK", flush=True)
print("DONE", flush=True)
