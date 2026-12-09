import tarfile, os
src = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\\native\\downloads\\sage-10.10.tar.gz'
out = r'D:\\sn\\singular-port\\mpi_upstream.py'
with tarfile.open(src, 'r:gz') as tf:
    for m in tf.getmembers():
        if m.name.endswith('src/sage/rings/polynomial/multi_polynomial_ideal.py'):
            f = tf.extractfile(m)
            open(out, 'wb').write(f.read())
            print('extracted', m.name, 'size', m.size)
            break