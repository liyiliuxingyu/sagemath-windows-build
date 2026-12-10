import time
t0 = time.time()
from sage.databases.sloane import SloaneEncyclopedia
print('installing sloane...', flush=True)
SloaneEncyclopedia.install_from_gz(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src\oeis-stripped.gz', r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src\oeis-names.gz', overwrite=True)
print('installed in', round(time.time()-t0,1), 's', flush=True)
from sage.features.sloane_database import SloaneOEIS
r = SloaneOEIS().is_present()
print('FEATURE sloane_database', bool(r), r.reason, flush=True)
print('lookup 60843:', SloaneEncyclopedia[60843], flush=True)
print('name 1:', SloaneEncyclopedia.sequence_name(1), flush=True)
