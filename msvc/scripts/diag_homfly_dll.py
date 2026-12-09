import ctypes
import os
envroot = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
dll = os.path.join(envroot, "Library", "bin", "homfly.dll")
print("dll exists:", os.path.exists(dll))
print("PATH contains Library\\bin:", any("Library" in p and p.rstrip("\\").endswith("bin") for p in os.environ.get("PATH", "").split(";")))
try:
    m = ctypes.CDLL(dll)
    print("loaded by full path: OK")
except OSError as e:
    print("load full path failed:", e)
try:
    m = ctypes.CDLL("homfly.dll")
    print("loaded by name: OK")
except OSError as e:
    print("load by name failed:", e)
print("PATH sample:", os.environ.get("PATH", "")[:300])
