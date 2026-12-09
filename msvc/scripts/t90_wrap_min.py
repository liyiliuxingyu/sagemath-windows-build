import os
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
os.add_dll_directory(r"D:\sn\sage-10.10\build\cp312\src\sage\libs\gap")
import sage.libs.gap.libgap
print("libgap ok")
