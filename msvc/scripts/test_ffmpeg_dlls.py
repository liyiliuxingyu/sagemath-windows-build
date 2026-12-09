import ctypes
import os
base = r"D:\sn\winports\ffmpeg\Library\bin"
envbin = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin"
os.environ["PATH"] = base + ";" + envbin + ";" + os.environ.get("PATH", "")
for name in ("avutil-61.dll", "swresample-7.dll", "swscale-10.dll", "avcodec-63.dll",
             "avformat-63.dll", "avfilter-12.dll", "avdevice-63.dll"):
    path = os.path.join(base, name)
    try:
        ctypes.WinDLL(path)
        print(name, "OK")
    except OSError as e:
        print(name, "FAIL:", e)
