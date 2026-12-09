from sage.all import *
K = CyclotomicField(4)
A = matrix(K, [[0,1],[-1,0]])
B = A.__class__.__new__(A.__class__, A.parent(), None, None, None)
denom = A._matrix.denominator()
B._matrix = denom * A._matrix
bound = B._charpoly_bound()
print("denom:", denom, "bound:", bound)
err = "x"
primes = list(B._split_primes(bound, [denom], err))
print("num primes:", len(primes), "primes:", primes)
print("product:", prod(primes) if primes else 1)
for p in primes:
    X = B._charpoly_mod(p)
    print("p", p, "X:", X.list())
print("multimodular:", A._charpoly_multimodular('x'))
print("hessenberg:", A._charpoly_hessenberg('x'))
