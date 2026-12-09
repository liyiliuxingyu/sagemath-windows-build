import tarfile
src = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\\native\\downloads\\sage-10.10.tar.gz'
out = r'D:\\sn\\singular-port\\infinity_upstream.py'
with tarfile.open(src, 'r:gz') as tf:
    for m in tf.getmembers():
        if m.name.endswith('src/sage/rings/infinity.py'):
            data = tf.extractfile(m).read().decode('utf-8', errors='replace')
            open(out,'w',encoding='utf-8').write(data)
            print('extracted', len(data))
            for i,l in enumerate(data.splitlines(),1):
                if 'oo' in l and ('=' in l) and not l.strip().startswith('#') and 'sage:' not in l and '"""' not in l:
                    print(i, l[:150])
            break