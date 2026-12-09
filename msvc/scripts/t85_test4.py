import subprocess, sys, os
cases = [
    ("ffelt_p61", "p=2**61-1; F=GF(p**2, 'I', implementation='pari_ffelt'); print('OK', F)"),
    ("ffelt_p64", "p=2**64+13; F=GF(p**2, 'I', implementation='pari_ffelt'); print('OK', F)"),
    ("ffelt_p128", "p=2**128+51; F=GF(p**2, 'I', implementation='pari_ffelt'); print('OK', F)"),
    ("default_p128_name", "F.<I> = GF((2**128+51)**2); print('OK', F)"),
]
env = dict(os.environ)
for name, code in cases:
    log = os.path.join(r"D:\sn\singular-port", "t85_r2_%s.log" % name)
    with open(log, "w", encoding="utf-8", errors="replace") as fh:
        r = subprocess.run([sys.executable, "-c", "from sage.all import *; " + code], stdout=fh, stderr=subprocess.STDOUT, env=env, timeout=300)
    txt = open(log, encoding="utf-8", errors="replace").read().strip().splitlines()
    print("===", name, "rc", r.returncode, "|", (txt[-1][:160] if txt else ""), flush=True)
print("DONE", flush=True)
