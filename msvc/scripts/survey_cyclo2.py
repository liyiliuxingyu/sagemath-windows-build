from sage.all import *
K = CyclotomicField(4)
A = matrix(K, [[0,1],[-1,0]])
print("type:", type(A))
print("A:", A)
for alg in (None, 'hessenberg', 'df', 'multimodular'):
    try:
        if alg is None:
            f = A.charpoly()
        else:
            f = A.charpoly(algorithm=alg)
        print(alg, "->", f)
    except Exception as e:
        print(alg, "ERROR", type(e).__name__, e)
print("hessenberg direct:", A._charpoly_hessenberg('x'))
print("df direct:", A._charpoly_df('x'))
# check matrix_cyclo_dense class file
B = matrix(K, 2, 2, [0,1,-1,0])
print("B type:", type(B), "charpoly:", B.charpoly())
