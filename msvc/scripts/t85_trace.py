import os, traceback
os.environ.setdefault("DOT_SAGE", r"D:\sn\winports\sage-tmp-dot")
from sage.all import *
p = 2**61 - 1
try:
    F = GF(p**2, implementation='pari_ffelt')
    print("ok", F)
except Exception as e:
    print("EXC", type(e).__name__, e)
    traceback.print_exc()
