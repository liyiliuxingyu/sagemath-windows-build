import sys
sys.path.insert(0, r"D:\sn\winports")
from conpty import ConPtySpawn
p = ConPtySpawn(r'python -c "print(12345)"', cols=120, rows=30)
out = b""
import time
deadline = time.time() + 10
while time.time() < deadline:
    data = p.read()
    if data:
        out += data
        if b"12345" in out:
            break
    else:
        time.sleep(0.1)
code = p.wait(timeout=5)
print("OUTPUT:", out[:200])
print("EXIT:", code)
p.close()
print("CONPTY_OK" if b"12345" in out else "CONPTY_PARTIAL")
