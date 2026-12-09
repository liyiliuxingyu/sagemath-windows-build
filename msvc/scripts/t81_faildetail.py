import os, re
L = r"D:\sn\singular-port"
for name in ["t81_verify_package_dir.log", "t81_verify_sageinspect.log", "t81_verify_sage_object.log", "t81_verify_temporary_file.log"]:
    p = os.path.join(L, name)
    print("="*20, name, os.path.exists(p))
    if not os.path.exists(p): continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    fails = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    print("failures:", len(fails))
    for blk in fails[:3]:
        print(blk[:700])
