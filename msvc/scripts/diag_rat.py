print('D0', flush=True)
from sage.rings.rational_field import QQ
print('D1', QQ(2)/3, flush=True)
try:
    print('D2 n:', (QQ(2)/3).n(20), flush=True)
except Exception as e:
    import traceback; traceback.print_exc()
print('D3 end', flush=True)
