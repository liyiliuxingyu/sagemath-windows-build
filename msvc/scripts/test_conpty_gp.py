import time
from winpty import PtyProcess
gp = r"D:\sn\winports\pari-gcc\gp.exe"
cmd = [gp, "--fast", "--emacs", "--quiet", "--stacksize", "10000000"]
p = PtyProcess.spawn(cmd, cwd=r"D:\sn\winports\pari-gcc")
time.sleep(2)
out = ""
try:
    out += p.read(4096)
except Exception as e:
    print("read err", e)
print("INITIAL:", repr(out[-500:]))
p.write("2+2\r\n")
time.sleep(1)
try:
    out2 = p.read(4096)
except Exception as e:
    out2 = "ERR:" + str(e)
print("AFTER:", repr(out2[-800:]))
p.write("quit\r\n")
time.sleep(1)
print("alive:", p.isalive())
try:
    p.close(force=True)
except Exception:
    pass
print("DONE")
