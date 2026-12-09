import os
os.environ['KENZO_FAS'] = 'D:/sn/winports/kenzo/kenzo.fasc'
from sage.libs.ecl import ecl_eval
# sanity: load monolith in embedded ECL
try:
    print('load ->', ecl_eval('(load "D:/sn/winports/kenzo/kenzo.fasc")'))
    print('package:', ecl_eval('(find-package :kenzo)'))
except Exception as e:
    print('embedded load FAIL', type(e).__name__, str(e)[:500])
from sage.features.kenzo import Kenzo
r = Kenzo().is_present()
print('FEATURE kenzo', bool(r), r.reason)
