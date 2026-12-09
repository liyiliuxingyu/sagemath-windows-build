
import os
base = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Lib\site-packages\_sagemath_editable_loader.py'
print("exists:", os.path.exists(base), "isdir:", os.path.isdir(base), "isfile:", os.path.isfile(base))
if os.path.isdir(base):
    entries = sorted(os.listdir(base))[:20]
    print("entries:", entries)
    sub = os.path.join(base, 'sage.misc')
    print("sage.misc exists:", os.path.exists(sub), "isdir:", os.path.isdir(sub))
    if os.path.isdir(sub):
        print("sage.misc entries:", sorted(os.listdir(sub))[:15])
