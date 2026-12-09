from sage.all import *
A = matrix([[0,1],[-1,0]])
try:
    print("A:", A)
    C = CyclotomicField(4)
    print("change_ring:", A.change_ring(C))
    print("is_diagonalizable:", A.change_ring(C).is_diagonalizable())
except Exception as e:
    import traceback; traceback.print_exc()
