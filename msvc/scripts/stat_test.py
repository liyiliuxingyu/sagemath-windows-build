import os, stat
p = r'D:snsage-10.10srcdoceninstallationarch-optional.txt'
st = os.lstat(p)
with open(p, 'rb') as f:
    fst = os.fstat(f.fileno())
print('path:', st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns)
print('fd  :', fst.st_dev, fst.st_ino, fst.st_size, fst.st_mtime_ns)
