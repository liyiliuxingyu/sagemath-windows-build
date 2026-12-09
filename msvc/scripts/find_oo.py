import tarfile, re
src = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\\native\\downloads\\sage-10.10.tar.gz'
pat = re.compile(r'^\s*oo\s*=\s*', re.M)
count=0
with tarfile.open(src, 'r:gz') as tf:
    for m in tf.getmembers():
        if not m.name.endswith(('.py','.pyx','.pxd')): continue
        if m.size > 2_000_000: continue
        try:
            data = tf.extractfile(m).read().decode('utf-8','replace')
        except Exception: continue
        for mt in pat.finditer(data):
            line = data[mt.start():data.find(chr(10), mt.start())][:150]
            print(m.name, '|', line)
            count+=1
            if count>15: raise SystemExit