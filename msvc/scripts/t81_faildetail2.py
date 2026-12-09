import os, re
L = r"D:\sn\singular-port"
for name in ["t81_verify2_sageinspect_py.log", "t81_verify2_sage_object_pyx.log", "t81_verify2_randstate_pyx.log"]:
    p = os.path.join(L, name)
    print("="*20, name, os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else 0)
    if not os.path.exists(p): continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    fails = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    print("failures:", len(fails))
    for blk in fails[:4]:
        print(blk[:600])
