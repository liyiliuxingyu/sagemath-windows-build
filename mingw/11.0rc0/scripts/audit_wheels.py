import zipfile, pefile, re, sys, os
pat=re.compile(r'^(msys-|cygwin|cyg)', re.I)
namepat=re.compile(r'(msys|cygwin|cyg)[^/]*\.(dll|exe)$', re.I)
for whl in sys.argv[1:]:
    z=zipfile.ZipFile(whl); n=0; bad=[]; names=[]
    for info in z.infolist():
        nm=info.filename
        if namepat.search(nm): names.append(nm)
        if not nm.lower().endswith(('.exe','.dll','.pyd')): continue
        data=z.read(info)
        try:
            pe=pefile.PE(data=data, fast_load=True); pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
            deps=[e.dll.decode(errors='replace') for e in getattr(pe,'DIRECTORY_ENTRY_IMPORT',[])]
            b=[x for x in deps if pat.match(x)]
            n+=1
            if b: bad.append((nm,b))
            pe.close()
        except Exception: pass
    print(os.path.basename(whl),'pe',n,'bad',len(bad),'namehits',len(names), names[:5], bad[:5], flush=True)
