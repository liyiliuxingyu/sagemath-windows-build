import os, re
L = r"D:\sn\singular-port"
p = os.path.join(L, "t81_verify2_sage_object_pyx.log")
txt = open(p, encoding="utf-8", errors="replace").read()
i = txt.find("f.save(t)")
print(txt[i:i+1600])
print("="*30)
p2 = os.path.join(L, "t81_verify2_randstate_pyx.log")
print(open(p2, encoding="utf-8", errors="replace").read()[-1200:])
