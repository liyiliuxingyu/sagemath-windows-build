p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-installer\gap-4.16.1-x86_64.exe"
data = open(p, "rb").read(2 * 1024 * 1024)
print("first 16 bytes:", data[:16])
for marker in (b"Inno Setup", b"Nullsoft", b"NSIS", b"7-Zip", b"InstallShield", b"WixBundle", b"MSI", b"MSCF"):
    idx = data.find(marker)
    print(marker, "->", idx)
tail = open(p, "rb").read()[-2*1024*1024:]
for marker in (b"Inno Setup", b"Nullsoft", b"NSIS", b"7-Zip", b"MSCF", b"MSI"):
    print("tail", marker, "->", tail.find(marker))
