import os, pefile, re
root=r'D:/Users/liyi/Documents/deepseek-harness/sagemath/mingw/dist/SageMath-11.0.rc0-win64'
bad=[]; n=0; errs=0
pat=re.compile(r'^(msys-|cygwin|cyg)', re.I)
for d,dirs,fs in os.walk(root):
    dirs[:] = [x for x in dirs if x!='__pycache__']
    for f in fs:
        if not f.lower().endswith(('.exe','.dll','.pyd')): continue
        p=os.path.join(d,f); n+=1
        try:
            pe=pefile.PE(p, fast_load=True); pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
            deps=[e.dll.decode(errors='replace') for e in getattr(pe,'DIRECTORY_ENTRY_IMPORT',[])]
            b=[x for x in deps if pat.match(x)]
            if b: bad.append((os.path.relpath(p,root), b))
            pe.close()
        except Exception as e: errs+=1
print('scanned',n,'errors',errs,'bad',len(bad))
for p,b in bad[:40]: print(p,b)
