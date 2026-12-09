import subprocess, shutil
for exe, args in [('plantri',['4']),('buckygen',['-d','22d']),('benzene',['2','p'])]:
    print(exe, 'which=', shutil.which(exe))
    p = subprocess.run([exe]+args, capture_output=True)
    print('  rc=', p.returncode, 'stdout[:40]=', p.stdout[:40], 'stderr[:120]=', p.stderr[:120])

from sage.features.graph_generators import Plantri, Buckygen, Benzene
for f in (Plantri(), Buckygen(), Benzene()):
    r = f.is_present()
    print('FEATURE', f.name, bool(r), r.reason)
