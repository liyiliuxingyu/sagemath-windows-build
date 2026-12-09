import os, ctypes
from sage.rings.rational_field import QQ
R=QQ['x,y']; x,y=R.gens()
Ic=R.ideal([x**2-1,y**2-1])
Id=R.ideal([x**2+y**2-1,x*y-1])
lib=ctypes.CDLL(os.path.join(os.environ['CONDA_PREFIX'],'Library','bin','libSingular.dll'))
lib.sage_factory_state.restype=ctypes.c_int
lib.sage_factory_state.argtypes=[ctypes.POINTER(ctypes.c_int)]
lib.sage_factory_set_rational.argtypes=[ctypes.c_int]
def st(tag):
    c=ctypes.c_int(); r=lib.sage_factory_state(ctypes.byref(c)); print(tag,'rational=',r,'char=',c.value, flush=True)
st('before')
print('c:', Ic.radical(), flush=True); st('after c')
print('d1:', Id.radical(), flush=True); st('after d1')
try:
    print('d2:', Id.radical(), flush=True)
except Exception as e:
    print('d2 FAILED:', str(e)[:120], flush=True); st('after fail')
lib.sage_factory_set_rational(1); st('forced on')
try:
    print('d3:', Id.radical(), flush=True)
except Exception as e:
    print('d3 FAILED:', str(e)[:120], flush=True)
