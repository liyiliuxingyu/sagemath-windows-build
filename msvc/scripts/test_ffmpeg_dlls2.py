import ctypes
import os
base = r"D:\sn\winports\ffmpeg\Library\bin"
envbin = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin"
os.environ["PATH"] = base + ";" + envbin + ";" + os.environ.get("PATH", "")
names = ["libwebpmux.dll","libwebp.dll","iconv.dll","liblzma.dll","dav1d.dll","rsvg-2-2.dll",
         "gobject-2.0-0.dll","glib-2.0-0.dll","cairo.dll","aom.dll","jxl.dll","jxl_threads.dll",
         "libmp3lame.DLL","opus.dll","SvtAv1Enc.dll","vorbis.dll","libx264-164.dll",
         "libx265.dll","openh264-8.dll"]
for n in names:
    p = os.path.join(base, n)
    exists = os.path.exists(p)
    if not exists:
        print(n, "MISSING FILE")
        continue
    try:
        ctypes.WinDLL(p)
        print(n, "OK")
    except OSError as e:
        print(n, "FAIL")
