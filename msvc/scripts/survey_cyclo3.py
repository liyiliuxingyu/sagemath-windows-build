from sage.all import *
K = CyclotomicField(4)
A = matrix(K, [[0,1],[-1,0]])
for p in (5, 13, 17, 29, 37):
    try:
        print("p=", p, "charpoly mod:", A._charpoly_mod(p))
        R, _ = A._reductions(p)
        print("  reductions:", R)
        M, L = K._reduction_matrix(p)
        print("  red matrix:", M, "L:", L)
    except Exception as e:
        import traceback; traceback.print_exc()
print("expected charpoly hessenberg:", A._charpoly_hessenberg('x'))
print("multimodular:", A._charpoly_multimodular('x'))
