from sage.all import *
print("import ok", flush=True)
K = FunctionField(GF(2), names=('x',)); K.inject_variables()
R = K['Y']; Y = R.gen()
L = K.extension(Y**3 + K.gen()**3*Y + K.gen(), names=('y',))
print("field ok", flush=True)
Q = L.space_of_holomorphic_differentials()
print("holo ok", Q, flush=True)
print("DONE", flush=True)
