import os
p = r'D:\sn\sage-10.10\src\doc\en\installation\arch-optional.txt'
st = os.lstat(p)
with open(p, 'rb') as f:
    fst = os.fstat(f.fileno())
print('path:', st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns, st.st_nlink, st.st_uid, st.st_gid)
print('fd  :', fst.st_dev, fst.st_ino, fst.st_size, fst.st_mtime_ns, fst.st_ctime_ns, fst.st_nlink, fst.st_uid, fst.st_gid)
