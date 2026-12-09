import ctypes
import os
base = r"D:\sn\winports\ffmpeg\Library\bin"
envbin = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin"
os.environ["PATH"] = base + ";" + envbin + ";" + os.environ.get("PATH", "")
fails = []
for name in sorted(os.listdir(base)):
    if not name.lower().endswith(".dll"):
        continue
    path = os.path.join(base, name)
    try:
        ctypes.WinDLL(path)
    except OSError:
        fails.append(name)
print("fail count:", len(fails))
for n in fails[:40]:
    print("FAIL", n)
