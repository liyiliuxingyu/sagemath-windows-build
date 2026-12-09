
import subprocess
r = subprocess.run(["msolve","-h"], capture_output=True)
print("returncode:", r.returncode)
print("stdout first 80 bytes:", r.stdout[:80])
print("expected:", b'\nmsolve library for polynomial system solving')
print("match:", r.stdout[:45] == b'\nmsolve library for polynomial system solving')
print("stderr first 80:", r.stderr[:80])
r2 = subprocess.run(["msolve","-h"], capture_output=True, text=True)
print("text first line:", repr(r2.stdout.splitlines()[0] if r2.stdout else None))
