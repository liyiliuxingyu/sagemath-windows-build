import os, ctypes
from sage.rings.rational_field import QQ
R=QQ['x,y']; x,y=R.gens()
Id=R.ideal([x**2+y**2-1,x*y-1])
lib=ctypes.CDLL(os.path.join(os.environ['CONDA_PREFIX'],'Library','bin','libSingular.dll'))
lib.sage_factory_state.restype=ctypes.c_int
lib.sage_factory_state.argtypes=[ctypes.POINTER(ctypes.c_int)]
lib.sage_factory_set_rational.argtypes=[ctypes.c_int]
def st(tag):
    c=ctypes.c_int(); r=lib.sage_factory_state(ctypes.byref(c)); print(tag,'rational=',r,'char=',c.value, flush=True)
for i in range(4):
    try:
        print('try', i, ':', Id.radical(), flush=True)
        st('ok')
        break
    except Exception as e:
        print('try', i, 'FAILED:', str(e).splitlines()[-1][:100], flush=True)
        st('fail')
        lib.sage_factory_set_rational(1)
        st('forced')
