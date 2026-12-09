import subprocess, sys, os, time
SAGE_ROOT = r"D:\sn\sage-10.10"
cmd = [sys.executable, "-u", "-m", "sage.doctest", "--serial", r"src\sage\misc\prandom.py"]
print("cmd:", cmd, flush=True)
t0 = time.time()
p = subprocess.run(cmd, cwd=SAGE_ROOT, capture_output=True, text=True, timeout=600)
print("rc:", p.returncode, "secs:", round(time.time()-t0,1), flush=True)
print("stdout tail:", (p.stdout or "")[-500:], flush=True)
print("stderr tail:", (p.stderr or "")[-800:], flush=True)
