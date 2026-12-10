
import os
f = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\polytopes_db_4d-1.0.spkg'
with open(f, 'rb') as fh:
    head = fh.read(32)
print('size GB:', round(os.path.getsize(f)/1e9, 2))
print('head:', head[:8], head.hex())
