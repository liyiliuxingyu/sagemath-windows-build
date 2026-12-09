import os, re
L = r"D:\sn\singular-port"
for name in ["t86_dt_constructor.log", "t86_dt_pari_ffelt.log", "t86_dt_residue_field.log"]:
    p = os.path.join(L, name)
    print("="*20, name)
    txt = open(p, encoding="utf-8", errors="replace").read()
    blocks = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    print("failures:", len(blocks))
    for b in blocks[:3]:
        print(b[:700])
