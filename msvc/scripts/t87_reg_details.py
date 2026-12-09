import os, re
L = r"D:\sn\singular-port"
for name in ["t87_dt_mpoly.log", "t87_dt_ff.log"]:
    p = os.path.join(L, name)
    print("="*20, name)
    if not os.path.exists(p):
        print("missing"); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    blocks = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    print("failure blocks:", len(blocks))
    for b in blocks[:4]:
        print(b[:500])
    print("--- tail ---")
    print(txt[-700:])
