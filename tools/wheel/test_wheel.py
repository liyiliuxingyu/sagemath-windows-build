"""Functional test for the self-contained SageMath wheel (run inside a venv)."""
import sys
print("python:", sys.version.split()[0], "prefix:", sys.prefix)

from sage.all import *
print("SAGE IMPORTED:", version())
print("factor:", factor(123456))
print("big factor:", factor(2**64 + 1))
R = PolynomialRing(QQ, 'x')
x = R.gen()
print("poly factor:", (x**4 - 1).factor())
M = matrix(GF(7), [[1, 2], [3, 4]])
print("matrix class:", type(M).__name__)
print("det:", M.det(), "charpoly:", M.charpoly())
print("sin(pi/3):", sin(pi/3))
try:
    print("group order:", SymmetricGroup(5).order())
except Exception as e:
    print("GROUP FAILED:", type(e).__name__, str(e)[:300])
print("GF(2^8) order:", GF(2**8).order())
S = MatrixSpace(QQ, 3, sparse=True)
A = S([[1, 2, 0], [0, 3, 4], [5, 0, 6]])
print("sparse rational det:", A.det(), "rank:", A.rank())
try:
    print("integral:", (x**2).integral())
except Exception as e:
    print("INTEGRAL FAILED:", type(e).__name__, str(e)[:300])
