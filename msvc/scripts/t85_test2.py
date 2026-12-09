import subprocess, sys, os
cases = [
    ("2^17", 2**17 + 1),
    ("2^32-5", 2**32 - 5),
    ("2^61-1", 2**61 - 1),
    ("2^63-25", 2**63 - 25),
    ("2^64+13", 2**64 + 13),
    ("2^128+51", 2**128 + 51),
]
env = dict(os.environ)
env["DOT_SAGE"] = r"D:\sn\winports\sage-tmp-dot"
code = "import sys; from sage.all import *; p = int(sys.argv[1]); F = GF(p**2, implementation='pari_ffelt'); print('OK', F)"
for name, p in cases:
    print("===", name, flush=True)
    try:
        r = subprocess.run([sys.executable, "-c", code, str(p)], env=env, capture_output=True, text=True, timeout=180)
        out = (r.stdout or "") + (r.stderr or "")
        print("rc", r.returncode, "|", out.strip().splitlines()[-1][:150] if out.strip() else "", flush=True)
    except subprocess.TimeoutExpired:
        print("TIMEOUT", flush=True)
print("DONE", flush=True)
