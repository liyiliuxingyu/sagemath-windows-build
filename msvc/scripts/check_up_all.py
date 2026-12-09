import tarfile
src = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\\native\\downloads\\sage-10.10.tar.gz'
with tarfile.open(src, 'r:gz') as tf:
    for m in tf.getmembers():
        if m.name.endswith('src/sage/all.py'):
            data = tf.extractfile(m).read().decode('utf-8', errors='replace')
            print('upstream all.py chars:', len(data), 'lines:', data.count(chr(10)))
            break