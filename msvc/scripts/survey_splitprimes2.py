from sage.all import *
K = CyclotomicField(4)
A = matrix(K, [[0,1],[-1,0]])
print("has _charpoly_bound:", hasattr(A, "_charpoly_bound"))
try:
    bound = A._charpoly_bound()
    print("bound:", bound)
except Exception as e:
    print("bound error:", e)
try:
    primes = list(A._split_primes(10**6, [1], "x"))
    print("some primes from split_primes(1e6):", primes[:20])
except Exception as e:
    import traceback; traceback.print_exc()
for p in [5,13,17,29,37,41,53,61,73,89,97,101,109,113]:
    X = A._charpoly_mod(p)
    print("p", p, "X:", X.list())
print("multimodular:", A._charpoly_multimodular('x'))
