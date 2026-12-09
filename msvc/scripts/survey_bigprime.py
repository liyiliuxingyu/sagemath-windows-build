from sage.all import *
from sage.matrix.matrix_integer_dense import _lift_crt
from sage.arith.multi_modular import MAX_MODULUS as MM
from sage.matrix.matrix_modn_dense_flint import MAX_MODULUS as MF
print("MAX_MODULUS multi_modular:", MM)
print("MAX_MODULUS modn_dense_flint:", MF)
K = CyclotomicField(4)
A = matrix(K, [[0,1],[-1,0]])
p = A._initial_split_prime([1])
print("initial split prime:", p)
X = A._charpoly_mod(p)
print("X at", p, ":", X.list())
M = _lift_crt(Matrix(ZZ, K.degree(), 3), [X])
print("lift single:", M)
primes = list(A._split_primes(10**6, [1], "x"))
print("primes:", primes)
res = [A._charpoly_mod(q) for q in primes]
print("residues:", [r.list() for r in res])
print("lift all:", _lift_crt(Matrix(ZZ, K.degree(), 3), res))
print("multimodular:", A._charpoly_multimodular('x'))
