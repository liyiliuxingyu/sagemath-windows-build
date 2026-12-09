
from sage.all import *
from sage.features.tdlib import Tdlib
print("Tdlib feature present:", Tdlib().is_present())
try:
    print("is_enabled:", Tdlib().is_enabled())
except Exception as e:
    print("is_enabled err:", e)
from sage.graphs.graph_decompositions import tdlib as t
G = graphs.HouseGraph()
T = t.treedecomposition_exact(G)
print("treedecomposition_exact ok, width:", t.get_width(T))
G2 = graphs.PetersenGraph()
T2 = t.treedecomposition_exact(G2)
print("Petersen width:", t.get_width(T2))
print("TDLIB_ENABLED:", __import__('sage.config', fromlist=['TDLIB_ENABLED']).TDLIB_ENABLED)
print("OK")
