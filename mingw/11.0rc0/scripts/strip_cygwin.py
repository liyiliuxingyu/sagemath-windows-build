import os, pefile, re, sys
root=sys.argv[1]
pat=re.compile(r'^(msys-|cygwin|cyg)', re.I)
deleted=[]
for d,dirs,fs in os.walk(root):
    dirs[:] = [x for x in dirs if x!='__pycache__']
    for f in fs:
        if not f.lower().endswith(('.exe','.dll','.pyd')): continue
        p=os.path.join(d,f)
        try:
            pe=pefile.PE(p, fast_load=True); pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
            deps=[e.dll.decode(errors='replace') for e in getattr(pe,'DIRECTORY_ENTRY_IMPORT',[])]
            pe.close()
        except Exception: continue
        if any(pat.match(x) for x in deps):
            os.remove(p); deleted.append(os.path.relpath(p,root))
print('deleted',len(deleted)); print('\n'.join(deleted[:50]))
