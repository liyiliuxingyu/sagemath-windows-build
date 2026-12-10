import os
obj = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\obj\modules.clang.obj"
dll = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\libgap.dll"
for p in (obj, dll):
    b = open(p, "rb").read()
    print(os.path.basename(p), "size", len(b),
          "| LoadLibraryA:", b"LoadLibraryA" in b,
          "| LoadLibrary failed:", b"LoadLibrary failed" in b,
          "| no support for dynamical:", b"no support for dynamical" in b)
print("dll timestamp:", os.path.getmtime(dll))
