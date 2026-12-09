import subprocess, sys, os
cases = [
    ("p17_65537", 65537),
    ("p32", 2**32 - 5),
    ("p61", 2**61 - 1),
    ("p63", 2**63 - 25),
    ("p64", 2**64 + 13),
    ("p128", 2**128 + 51),
]
code = "import sys; from sage.all import *; p = int(sys.argv[1]); F = GF(p**2, implementation='pari_ffelt'); print('OK', F)"
env = dict(os.environ)
for name, p in cases:
    log = os.path.join(r"D:\sn\singular-port", "t85_r_%s.log" % name)
    with open(log, "w", encoding="utf-8", errors="replace") as fh:
        r = subprocess.run([sys.executable, "-c", code, str(p)], stdout=fh, stderr=subprocess.STDOUT, env=env, timeout=300)
    txt = open(log, encoding="utf-8", errors="replace").read().strip().splitlines()
    print("===", name, "rc", r.returncode, "|", (txt[-1][:150] if txt else ""), flush=True)
print("DONE", flush=True)
