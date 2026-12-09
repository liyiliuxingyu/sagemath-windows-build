import tarfile
src = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\\native\\downloads\\sage-10.10.tar.gz'
out = r'D:\\sn\\singular-port\\all_upstream.py'
with tarfile.open(src, 'r:gz') as tf:
    for m in tf.getmembers():
        if m.name.endswith('src/sage/all.py'):
            open(out,'wb').write(tf.extractfile(m).read())
            print('extracted', m.name)
            break