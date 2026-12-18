import sys, os, zipfile, shutil

def fix(src, dst):
    zin = zipfile.ZipFile(src)
    names = zin.namelist()
    top_di = sorted(set(x.split('/')[0] for x in names if x.split('/')[0].endswith('.dist-info')))
    assert len(top_di)==2 and 'numpy-2.5.5.dist-info' in top_di, top_di
    zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
    moved = 0
    for info in zin.infolist():
        name = info.filename
        data = zin.read(name)
        if name.startswith('numpy-2.5.5.dist-info/'):
            name = '.data/purelib/' + name
            moved += 1
        elif name == 'sagemath-10.10.dist-info/RECORD':
            data = data.replace(b'numpy-2.5.5.dist-info/', b'.data/purelib/numpy-2.5.5.dist-info/')
        zi = zipfile.ZipInfo(name, date_time=info.date_time)
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.external_attr = info.external_attr
        zout.writestr(zi, data)
    zout.close(); zin.close()
    print('moved', moved, 'entries ->', dst, os.path.getsize(dst))

if __name__ == '__main__':
    fix(sys.argv[1], sys.argv[2])