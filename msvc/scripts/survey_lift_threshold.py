from sage.all import *
from sage.matrix.matrix_integer_dense import _lift_crt
def test(ring, entries, nr, nc):
    X = matrix(ring, nr, nc, entries)
    try:
        L = _lift_crt(Matrix(ZZ, nr, nc), [X])
        print("single p =", ring.order(), "X:", entries, "-> lift:", L.list())
    except Exception as e:
        print("single p =", ring.order(), "ERROR", type(e).__name__, e)
for p in (5, 101, 2147483629, 2147483647):
    test(GF(p), [1,0,1,0,0,0], 2, 3)
test(GF(3037000493), [1,0,1,0,0,0], 2, 3)
print("mod_int size check:")
from sage.matrix.matrix_modn_dense_flint import Matrix_modn_dense_flint
print("cimport ok")
# try two small primes
T1 = matrix(GF(5), 2, 3, [1,0,1,0,0,0])
T2 = matrix(GF(13), 2, 3, [1,0,1,0,0,0])
print("two small:", _lift_crt(Matrix(ZZ,2,3), [T1,T2]).list())
