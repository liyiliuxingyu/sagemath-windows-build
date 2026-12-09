import sage.all as sage
from sage.matrix.matrix_space import MatrixSpace
from sage.rings.integer_ring import ZZ
from sage.rings.rational_field import QQ
print('M0 start', flush=True)
# dense mod p (FLINT backend)
p = 97; F = sage.GF(p)
M = MatrixSpace(F, 3)([[1,2,3],[4,5,6],[7,8,11]])
print('M1 det', M.det(), flush=True)
print('M2 rank', M.rank(), flush=True)
print('M3 inverse', M.inverse(), flush=True)
print('M4 charpoly', M.charpoly(), flush=True)
print('M5 minpoly', M.minpoly(), flush=True)
print('M6 echelon', M.echelon_form(), flush=True)
print('M7 kernel', M.right_kernel_matrix(), flush=True)
print('M8 solve', M.solve_right(sage.vector(F,[1,0,1])), flush=True)
# sparse mod p
S = MatrixSpace(F, 3, sparse=True)([[1,2,0],[0,5,6],[7,0,11]])
print('M9 sparse det', S.det(), 'rank', S.rank(), flush=True)
print('M10 sparse solve', S.solve_right(sage.vector(F,[1,0,1])), flush=True)
# dense integer
A = MatrixSpace(ZZ, 3)([[1,2,3],[4,5,6],[7,8,11]])
print('M11 ZZ det', A.det(), 'rank', A.rank(), flush=True)
print('M12 ZZ charpoly', A.charpoly(), flush=True)
print('M13 ZZ minpoly', A.minpoly(), flush=True)
# sparse integer (patched)
B = MatrixSpace(ZZ, 3, sparse=True)([[1,2,0],[0,5,6],[7,0,11]])
print('M14 ZZsparse det', B.det(), 'rank', B.rank(), flush=True)
print('M15 ZZsparse charpoly', B.charpoly(), flush=True)
print('M16 ZZsparse solve', B.solve_right(sage.vector(ZZ,[1,0,1])), flush=True)
# rational
Qm = MatrixSpace(QQ, 3)([[1,2,3],[4,5,6],[7,8,11]])
print('M17 QQ det', Qm.det(), 'inverse', Qm.inverse(), flush=True)
print('M18 QQ solve', Qm.solve_right(sage.vector(QQ,[1,0,1])), flush=True)
print('M19 ALL OK', flush=True)
